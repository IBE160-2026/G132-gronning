from concurrent.futures import ThreadPoolExecutor
from threading import Event
from unittest.mock import patch
import unittest
from auth import Account, AuthService, hash_password, verify_password, load_account, SESSION_SECONDS

class AuthTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.account = Account('test', hash_password('secret'))

    def setUp(self):
        self.now = 100
        self.auth = AuthService(lambda: self.now)

    def test_password_and_configuration(self):
        self.assertTrue(verify_password('secret', self.account.password_hash))
        self.assertFalse(verify_password('wrong', self.account.password_hash))
        self.assertNotEqual(hash_password('secret'), self.account.password_hash)
        for env in [{'FORECAST_AUTH_MODE':'local'}, {'FORECAST_AUTH_USERNAME':'x'}, {'FORECAST_AUTH_MODE':'other'}, {'FORECAST_AUTH_MODE':'local','FORECAST_AUTH_USERNAME':'x','FORECAST_AUTH_PASSWORD_HASH':'bad'}]:
            with self.assertRaises(ValueError): load_account(env)
        self.assertEqual(load_account({'FORECAST_AUTH_MODE':'local','FORECAST_AUTH_USERNAME':'test','FORECAST_AUTH_PASSWORD_HASH':self.account.password_hash}), self.account)

    def test_throttle(self):
        for _ in range(5): self.assertIsNone(self.auth.login('test','wrong',self.account))
        self.assertIsNone(self.auth.login('test','secret',self.account))
        self.now += 60
        self.assertIsNotNone(self.auth.login('test','secret',self.account))

    def test_session_role_expiry_revoke_restart(self):
        token = self.auth.login('test','secret',self.account)
        self.assertEqual(self.auth.validate(token,self.account), self.account)
        self.assertIsNone(self.auth.validate('fake',self.account))
        self.assertIsNone(self.auth.validate(token,Account('test',self.account.password_hash,'other')))
        self.assertIsNone(AuthService().validate(token,self.account))
        self.auth.revoke(token)
        self.assertIsNone(self.auth.validate(token,self.account))
        token = self.auth.login('test','secret',self.account)
        self.now += SESSION_SECONDS
        self.assertIsNone(self.auth.validate(token,self.account))
        self.assertFalse(self.auth._sessions)
        self.assertIsNone(self.auth.login('test','secret',Account('test',self.account.password_hash,'other')))

    def test_unknown_and_empty_names_with_correct_password(self):
        for username in ('unknown', ''):
            self.assertIsNone(self.auth.login(username, 'secret', self.account))
            self.assertFalse(self.auth._sessions)

    def test_session_operations_continue_during_password_verification(self):
        token = self.auth.login('test', 'secret', self.account)
        entered, release = Event(), Event()
        def waiting_verify(*args):
            entered.set()
            if not release.wait(5):
                raise TimeoutError('verification wait')
            return True
        with patch('auth.verify_password', side_effect=waiting_verify), ThreadPoolExecutor(max_workers=2) as pool:
            login_result = pool.submit(self.auth.login, 'test', 'secret', self.account)
            try:
                self.assertTrue(entered.wait(2))
                validation = pool.submit(self.auth.validate, token, self.account)
                self.assertEqual(validation.result(timeout=2), self.account)
                pool.submit(self.auth.revoke, token).result(timeout=2)
                self.assertIsNone(self.auth.validate(token, self.account))
            finally:
                release.set()
            self.assertIsNotNone(login_result.result(timeout=2))

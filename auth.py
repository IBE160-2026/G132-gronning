"""Lokal planleggerinnlogging med serverkontroll av identitet og sesjon."""
from dataclasses import dataclass
import base64
import hashlib
import hmac
import os
import secrets
import threading
import time

ITERATIONS = 600_000
SESSION_SECONDS = 8 * 60 * 60
DEMO_USERNAME = 'planlegger'
DEMO_PASSWORD = 'Friluft-demo-2026'


def hash_password(password):
    salt = secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac('sha256', password.encode(), salt, ITERATIONS)
    return 'pbkdf2_sha256$600000$' + base64.b64encode(salt).decode() + '$' + base64.b64encode(digest).decode()


def _decode_hash(encoded):
    try:
        algorithm, iterations, salt, digest = encoded.split('$')
        salt, digest = base64.b64decode(salt, validate=True), base64.b64decode(digest, validate=True)
        if algorithm != 'pbkdf2_sha256' or iterations != '600000' or len(salt) < 16 or len(digest) != 32:
            raise ValueError
        return salt, digest
    except (ValueError, TypeError):
        raise ValueError('Ugyldig passordhash.') from None


def verify_password(password, encoded):
    salt, expected = _decode_hash(encoded)
    actual = hashlib.pbkdf2_hmac('sha256', password.encode(), salt, ITERATIONS)
    return hmac.compare_digest(actual, expected)


@dataclass(frozen=True)
class Account:
    username: str
    password_hash: str
    role: str = 'planlegger'


_DEMO_HASH = hash_password(DEMO_PASSWORD)


def load_account(environment=None):
    env = os.environ if environment is None else environment
    mode = env.get('FORECAST_AUTH_MODE', 'demo')
    username = env.get('FORECAST_AUTH_USERNAME', '')
    password_hash = env.get('FORECAST_AUTH_PASSWORD_HASH', '')
    if mode == 'demo' and not username and not password_hash:
        return Account(DEMO_USERNAME, _DEMO_HASH)
    if mode != 'local' or not username.strip() or not password_hash:
        raise ValueError('Innlogging er ikke konfigurert. Sett FORECAST_AUTH_MODE=local, FORECAST_AUTH_USERNAME og FORECAST_AUTH_PASSWORD_HASH.')
    _decode_hash(password_hash)
    return Account(username, password_hash)


class AuthService:
    def __init__(self, clock=time.monotonic):
        self.clock = clock
        self._sessions = {}
        self._attempts = {}
        self._lock = threading.RLock()
        self._login_lock = threading.Lock()

    def _prune(self, now):
        self._sessions = {k: v for k, v in self._sessions.items() if v[1] > now}
        self._attempts = {k: v for k, v in self._attempts.items() if v[1] > now}

    def login(self, username, password, account):
        with self._login_lock:
            with self._lock:
                now = self.clock()
                self._prune(now)
                count, _ = self._attempts.get(account, (0, now + 60))
                if count >= 5:
                    return None
            valid = verify_password(password, account.password_hash)
            with self._lock:
                if not (hmac.compare_digest(username.encode(), account.username.encode()) and valid and account.role == 'planlegger'):
                    self._attempts[account] = (count + 1, self.clock() + 60)
                    return None
                self._attempts.pop(account, None)
                token = secrets.token_urlsafe(32)
                self._sessions[token] = (account, self.clock() + SESSION_SECONDS)
                return token

    def validate(self, token, account):
        with self._lock:
            self._prune(self.clock())
            session = self._sessions.get(token) if isinstance(token, str) else None
            if session and session[0] == account and account.role == 'planlegger':
                return account
            return None

    def revoke(self, token):
        with self._lock:
            if isinstance(token, str):
                self._sessions.pop(token, None)


# Modulen deles mellom appkjøringer og nettleserøkter. Registeret ligger bare
# i minnet og forsvinner når serveren starter på nytt.
service = AuthService()

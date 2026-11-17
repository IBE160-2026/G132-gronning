"""Lag lokal passordhash uten passord i prosessargumentene."""
from getpass import getpass, GetPassWarning
import warnings
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from auth import hash_password

def main():
    try:
        with warnings.catch_warnings():
            warnings.simplefilter('error', GetPassWarning)
            password = getpass('Nytt passord: ')
            confirmation = getpass('Gjenta passord: ')
    except GetPassWarning:
        raise SystemExit('Skjult passordinndata er ikke tilgjengelig. Bruk en interaktiv terminal.') from None
    if not password or password != confirmation:
        raise SystemExit('Passordene må være like og ikke tomme.')
    print(hash_password(password))


if __name__ == '__main__':
    main()

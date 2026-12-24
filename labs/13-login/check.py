"""Attacks a login app the way a tester would, and says which holes are open.

Usage: python3 check.py login_broken.py
It calls the app inside this program. Nothing is sent over a network.
"""
import importlib.util
import io
import sys
import time
from pathlib import Path
from urllib.parse import urlencode

GOOD = 'correct horse battery staple'


class Browser:
    """Keeps a cookie and sends requests straight into the app."""

    def __init__(self, app, address='127.0.0.1'):
        self.app, self.address, self.cookie, self.set_cookie = app, address, '', ''

    def send(self, method, path, **form):
        body, seen = urlencode(form).encode(), {}
        environ = {'REQUEST_METHOD': method, 'PATH_INFO': path, 'CONTENT_LENGTH': str(len(body)), 'wsgi.input': io.BytesIO(body),
                   'HTTP_COOKIE': self.cookie, 'REMOTE_ADDR': self.address, 'HTTP_HOST': '127.0.0.1:8013'}
        page = b''.join(self.app(environ, lambda status, headers: seen.update(status=int(status[:3]), headers=headers))).decode()
        for key, value in seen['headers']:
            if key == 'Set-Cookie':
                self.set_cookie, self.cookie = value, value.split(';')[0]
        return seen['status'], page


def fresh(App):
    app = App()
    alice = Browser(app)
    alice.send('POST', '/register', name='alice', password=GOOD)
    return app, alice


def works(App):
    """A normal person can sign up, log in, save a note and log out"""
    app, alice = fresh(App)
    wrong = Browser(app).send('POST', '/login', name='alice', password='not the password')[0]
    logged_in = alice.send('POST', '/login', name='alice', password=GOOD)[0]
    alice.send('POST', '/note', note='buy milk')
    return wrong == 401 and logged_in == 200 and 'buy milk' in alice.send('GET', '/me')[1]


def sql_injection(App):
    """1. A crafted name can't log in without the password"""
    for name, password in (("alice' --", 'x'), ('alice', "' OR '1'='1"), ("' OR 1=1 --", 'x')):
        app, _ = fresh(App)
        thief = Browser(app)
        try:
            thief.send('POST', '/login', name=name, password=password)
        except Exception:  # a crash on a quote mark also means the text reached the SQL
            return False
        if thief.send('GET', '/me')[0] == 200:
            return False
    # An honest name with a quote mark is the simplest test: it breaks any SQL glued together from strings.
    app = App()
    person = Browser(app)
    person.send('POST', '/register', name="o'brien", password=GOOD)
    try:
        return person.send('POST', '/login', name="o'brien", password=GOOD)[0] == 200
    except Exception:
        return False


def stored_password(App):
    """2. A stolen database doesn't reveal passwords"""
    app = App()
    for name in ('alice', 'bob'):
        Browser(app).send('POST', '/register', name=name, password=GOOD)
    dump = '\n'.join(app.db.iterdump())
    rows = [[str(v) for v in row if v != name] for name in ('alice', 'bob')
            for row in app.db.execute('SELECT * FROM users WHERE name = ?', (name,))]
    start = time.perf_counter()
    Browser(app).send('POST', '/login', name='alice', password=GOOD)
    slow_enough = time.perf_counter() - start > 0.02  # a fast hash takes microseconds
    return GOOD not in dump and GOOD.encode().hex() not in dump.lower() and rows[0] != rows[1] and slow_enough


def weak_password(App):
    """3. Short and very common passwords are refused, long ones without symbols are allowed"""
    app = App()
    refused = [Browser(app).send('POST', '/register', name=f'u{i}', password=p)[0] == 400
               for i, p in enumerate(('hunter2', 'Passw0rd!', 'passwordpassword'))]
    return all(refused) and Browser(app).send('POST', '/register', name='ok', password=GOOD)[0] == 200


def guessing(App):
    """4. Password guessing gets slowed down, and one attacker can't lock the owner out"""
    app, alice = fresh(App)
    thief = Browser(app, '10.0.0.66')
    codes = [thief.send('POST', '/login', name='alice', password=f'guess {i}')[0] for i in range(12)]
    return 429 in codes and alice.send('POST', '/login', name='alice', password=GOOD)[0] == 200


def name_leak(App):
    """5. The answer doesn't reveal which names have accounts"""
    app, _ = fresh(App)
    def attempt(name):
        start = time.perf_counter()
        return Browser(app).send('POST', '/login', name=name, password='wrong wrong wrong'), time.perf_counter() - start
    (real, real_time), (fake, fake_time) = attempt('alice'), attempt('nobody')
    return real == fake and fake_time > real_time / 3


def session_token(App):
    """6. Session tokens can't be guessed, and logging out really ends the session"""
    app, alice = fresh(App)
    tokens = []
    for _ in range(3):
        alice.send('POST', '/login', name='alice', password=GOOD)
        tokens.append(alice.cookie.split('=', 1)[1])
    stolen = Browser(app)
    stolen.cookie = alice.cookie
    alice.send('POST', '/logout')
    return len(set(tokens)) == 3 and min(map(len, tokens)) >= 22 and stolen.send('GET', '/me')[0] == 401


def cookie_flags(App):
    """7. The session cookie is hidden from scripts, other sites and plain HTTP"""
    app, alice = fresh(App)
    alice.send('POST', '/login', name='alice', password=GOOD)
    flags = {part.strip().lower() for part in alice.set_cookie.split(';')[1:]}
    return {'httponly', 'secure'} <= flags and bool({'samesite=lax', 'samesite=strict'} & flags)


def script_in_page(App):
    """8. Text a user typed can't run as code on the page"""
    app, alice = fresh(App)
    alice.send('POST', '/login', name='alice', password=GOOD)
    alice.send('POST', '/note', note='<script>alert(1)</script>')
    page = alice.send('GET', '/me')[1]
    return '<script>' not in page and 'alert(1)' in page


CHECKS = (works, sql_injection, stored_password, weak_password, guessing, name_leak, session_token, cookie_flags, script_in_page)


def run(path):
    spec = importlib.util.spec_from_file_location('login_under_test', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    results = {}
    for check in CHECKS:
        try:
            results[check.__name__] = bool(check(module.App))
        except Exception as exc:
            results[check.__name__] = False
            print(f'      ({check.__name__} stopped: {type(exc).__name__}: {exc})')
    return results


if __name__ == '__main__':
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_file():
        sys.exit(__doc__)
    outcome = run(sys.argv[1])
    for check in CHECKS:
        print(('ok    ' if outcome[check.__name__] else 'OPEN  ') + check.__doc__)
    still_open = sum(not v for v in outcome.values())
    print(f'\n{still_open} still open' if still_open else '\nAll checks pass. That means these 8 holes are closed, not that the app is safe for real users.')
    sys.exit(bool(still_open))

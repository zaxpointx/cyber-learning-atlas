"""One way to close the 8 holes in login_broken.py. Try your own fix before reading this.

Real projects should use a maintained login library. This shows what such a library does for you.
"""
import hashlib
import hmac
import html
import os
import secrets
import sqlite3
import time
from http import cookies
from urllib.parse import parse_qs
from wsgiref.simple_server import make_server


# A real app checks against a big list of leaked passwords. This short one shows the idea.
COMMON = {'passwordpassword', '123456789012345', 'qwertyuiopasdfgh', 'letmeinletmeinletmein'}
SCRYPT = dict(n=2**17, r=8, p=1, maxmem=2**28)  # the OWASP setting: about 128 MB of memory for every guess
MAX_TRIES, WINDOW = 10, 15 * 60  # 10 wrong guesses per name and address, then wait up to 15 minutes
SESSION_SECONDS = 8 * 60 * 60


def hash_password(password, salt):
    return hashlib.scrypt(password.encode(), salt=salt, **SCRYPT)


class App:
    def __init__(self, path=':memory:'):
        self.db = sqlite3.connect(path)
        self.db.execute('CREATE TABLE IF NOT EXISTS users (name TEXT PRIMARY KEY, salt BLOB, password BLOB, note TEXT)')
        self.sessions = {}  # token -> (name, when it expires)
        self.failures = {}  # (name, address) -> times of recent wrong guesses
        self.decoy = os.urandom(16)

    # ---- accounts ----
    def register(self, name, password):
        if not name or not password:
            return '400 Bad Request', 'Name and password are required.', None
        if len(password) < 15 or password.lower() in COMMON:  # NIST: 15 or more characters when a password is the only lock
            return '400 Bad Request', 'Use at least 15 characters, and not a common password. A few random words work well.', None
        salt = os.urandom(16)
        try:
            self.db.execute('INSERT INTO users VALUES (?, ?, ?, ?)', (name, salt, hash_password(password, salt), ''))
        except sqlite3.IntegrityError:
            return '409 Conflict', 'That name is taken.', None
        self.db.commit()
        return '200 OK', 'Account made. Now log in.', None

    def login(self, name, password, client):
        now, key = time.time(), (name, client)
        recent = [t for t in self.failures.get(key, []) if now - t < WINDOW]
        if len(recent) >= MAX_TRIES:
            return '429 Too Many Requests', 'Too many tries. Wait a while.', None
        row = self.db.execute('SELECT salt, password FROM users WHERE name = ?', (name,)).fetchone()
        salt, stored = row or (self.decoy, b'')
        # Hash even when the name doesn't exist, so both answers take the same time.
        if not hmac.compare_digest(hash_password(password, salt), stored):
            self.failures[key] = recent + [now]
            return '401 Unauthorized', 'Wrong name or password.', None
        self.failures.pop(key, None)
        token = secrets.token_urlsafe(32)
        self.sessions[token] = (name, now + SESSION_SECONDS)
        return '200 OK', 'Logged in.', f'session={token}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age={SESSION_SECONDS}'

    def logout(self, token):
        self.sessions.pop(token, None)
        return '200 OK', 'Logged out.', 'session=; Path=/; Max-Age=0'

    def who(self, token):
        name, expires = self.sessions.get(token, (None, 0))
        return name if time.time() < expires else None

    # ---- pages ----
    def me(self, token):
        name = self.who(token)
        if not name:
            return '401 Unauthorized', 'Log in first.', None
        note = self.db.execute('SELECT note FROM users WHERE name = ?', (name,)).fetchone()[0]
        return '200 OK', f'<h1>Hello {html.escape(name)}</h1><p>Your note: {html.escape(note)}</p>', None

    def save_note(self, token, note):
        name = self.who(token)
        if not name:
            return '401 Unauthorized', 'Log in first.', None
        self.db.execute('UPDATE users SET note = ? WHERE name = ?', (note, name))
        self.db.commit()
        return '200 OK', 'Saved.', None

    def home(self):
        form = '<form method="post" action="/{0}"><input name="name"><input name="password" type="password"><button>{0}</button></form>'
        return '200 OK', form.format('register') + form.format('login') + '<a href="/me">me</a>', None

    # ---- plumbing: turns a web request into one of the calls above ----
    def __call__(self, environ, start_response):
        size = int(environ.get('CONTENT_LENGTH') or 0)
        form = {k: v[0] for k, v in parse_qs(environ['wsgi.input'].read(size).decode()).items()} if size else {}
        jar = cookies.SimpleCookie(environ.get('HTTP_COOKIE', ''))
        token = jar['session'].value if 'session' in jar else ''
        route = (environ['REQUEST_METHOD'], environ['PATH_INFO'])
        if route == ('GET', '/'):
            status, body, cookie = self.home()
        elif route == ('POST', '/register'):
            status, body, cookie = self.register(form.get('name', ''), form.get('password', ''))
        elif route == ('POST', '/login'):
            status, body, cookie = self.login(form.get('name', ''), form.get('password', ''), environ.get('REMOTE_ADDR', ''))
        elif route == ('POST', '/logout'):
            status, body, cookie = self.logout(token)
        elif route == ('GET', '/me'):
            status, body, cookie = self.me(token)
        elif route == ('POST', '/note'):
            status, body, cookie = self.save_note(token, form.get('note', ''))
        else:
            status, body, cookie = '404 Not Found', 'Nothing here.', None
        headers = [('Content-Type', 'text/html; charset=utf-8')]
        if cookie:
            headers.append(('Set-Cookie', cookie))
        start_response(status, headers)
        return [body.encode()]


if __name__ == '__main__':
    print('http://127.0.0.1:8013  (only this computer can reach it, Ctrl+C stops it)')
    make_server('127.0.0.1', 8013, App()).serve_forever()

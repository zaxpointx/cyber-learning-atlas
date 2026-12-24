"""A tiny login app with 8 holes in it, on purpose. Never put this on a real network.

Copy it to login_mine.py and fix it there.
Run it:    python3 login_broken.py    then open http://127.0.0.1:8013
Attack it: python3 check.py login_broken.py
"""
import sqlite3
from http import cookies
from urllib.parse import parse_qs
from wsgiref.simple_server import make_server


class App:
    def __init__(self, path=':memory:'):
        self.db = sqlite3.connect(path)
        self.db.execute('CREATE TABLE IF NOT EXISTS users (name TEXT PRIMARY KEY, password TEXT, note TEXT)')
        self.sessions = {}
        self.next_session = 1000

    # ---- accounts ----
    def register(self, name, password):
        if not name or not password:
            return '400 Bad Request', 'Name and password are required.', None
        try:
            self.db.execute('INSERT INTO users VALUES (?, ?, ?)', (name, password, ''))
        except sqlite3.IntegrityError:
            return '409 Conflict', 'That name is taken.', None
        self.db.commit()
        return '200 OK', 'Account made. Now log in.', None

    def login(self, name, password, client):
        if not self.db.execute(f"SELECT 1 FROM users WHERE name = '{name}'").fetchone():
            return '401 Unauthorized', 'No such user.', None
        row = self.db.execute(f"SELECT name FROM users WHERE name = '{name}' AND password = '{password}'").fetchone()
        if not row:
            return '401 Unauthorized', 'Wrong password.', None
        self.next_session += 1
        token = str(self.next_session)
        self.sessions[token] = row[0]
        return '200 OK', 'Logged in.', f'session={token}; Path=/'

    def logout(self, token):
        return '200 OK', 'Logged out.', 'session=; Path=/; Max-Age=0'

    # ---- pages ----
    def me(self, token):
        name = self.sessions.get(token)
        if not name:
            return '401 Unauthorized', 'Log in first.', None
        note = self.db.execute('SELECT note FROM users WHERE name = ?', (name,)).fetchone()[0]
        return '200 OK', f'<h1>Hello {name}</h1><p>Your note: {note}</p>', None

    def save_note(self, token, note):
        name = self.sessions.get(token)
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

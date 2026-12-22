"""Reopens each hole in the fixed login, one at a time, and confirms check.py notices exactly that one."""
import concurrent.futures
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check  # noqa: E402

HOLES = {
    'sql_injection': [("'SELECT salt, password FROM users WHERE name = ?', (name,)", '''f"SELECT salt, password FROM users WHERE name = '{name}'"''')],
    'stored_password': [('hashlib.scrypt(password.encode(), salt=salt, **SCRYPT)', 'hashlib.sha256(salt + password.encode()).digest()')],
    'weak_password': [('len(password) < 15 or password.lower() in COMMON', 'len(password) < 8')],
    'guessing': [('MAX_TRIES, WINDOW = 10,', 'MAX_TRIES, WINDOW = 10**6,')],
    'name_leak': [("'401 Unauthorized', 'Wrong name or password.'", "'401 Unauthorized', 'Wrong password.' if row else 'No such user.'")],
    'session_token': [('        self.sessions.pop(token, None)\n', '')],
    'cookie_flags': [('HttpOnly; Secure; ', 'Secure; ')],
    'script_in_page': [('html.escape(note)', 'note')],
}


def reopen(hole):
    text = (HERE / 'login_fixed.py').read_text()
    for old, new in HOLES[hole]:
        assert text.count(old) == 1, (hole, old)
        text = text.replace(old, new)
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / 'login_reopened.py'
        path.write_text(text)
        return {name for name, ok in check.run(str(path)).items() if not ok}


if __name__ == '__main__':
    assert all(check.run(str(HERE / 'login_fixed.py')).values()), 'the fixed login should pass'
    assert sum(not ok for ok in check.run(str(HERE / 'login_broken.py')).values()) == 8, 'the broken login should show 8 holes'
    with concurrent.futures.ProcessPoolExecutor(4) as pool:
        for hole, found in zip(HOLES, pool.map(reopen, HOLES)):
            print('ok  ' if found == {hole} else 'BAD ', hole, sorted(found))
            assert found == {hole}
    print('every check catches its own hole')

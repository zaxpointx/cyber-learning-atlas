# Lab 13: Build a login, break it, fix it

**Goal:** take a working but badly built login, prove 8 ways in, and close them one at a time.
**Time:** 3 to 5 hours, fine to split over a week. **Level:** beginner to intermediate (some Python).
**ATT&CK:** [T1190 Exploit Public-Facing Application](https://attack.mitre.org/techniques/T1190/), [T1110 Brute Force](https://attack.mitre.org/techniques/T1110/), [T1539 Steal Web Session Cookie](https://attack.mitre.org/techniques/T1539/).
**D3FEND:** [Strong Password Policy](https://d3fend.mitre.org/technique/d3f:StrongPasswordPolicy/).
**Covers:** Security+ application attacks, authentication and secure coding.

## Why this lab

Almost every app you build will have a login, and AI tools will happily write you a broken one that looks fine. After this lab you can look at a login and know the first 8 things to check. [INFERRED]

You get three files in [13-login/](13-login/):

- [login_broken.py](13-login/login_broken.py): a small login app with 8 holes in it.
- [check.py](13-login/check.py): attacks any version of the app and lists which holes are open.
- [login_fixed.py](13-login/login_fixed.py): one good answer. Don't open it until you've tried.

It only listens on your own computer (127.0.0.1), and the checker never uses a network. You need Python with scrypt: Homebrew and python.org versions have it, but the Python that ships with Apple's tools may not. Test with `python3 -c "import hashlib; hashlib.scrypt"`. No output means you're good.

## Steps

### Part A: see it work, then see it fail

1. `cd labs/13-login` and run `python3 login_broken.py`. Open http://127.0.0.1:8013, make an account with a made-up password, log in, and click "me". Stop it with Ctrl+C.
2. Read the app before you attack it. Write down every problem you can spot. Keep that list, because comparing it with the real 8 is the best part of the lab.
3. Run `python3 check.py login_broken.py`. It should say 8 still open.
4. Do one break by hand. Start the app again, make an account called `alice`, then log in with the name `alice' --` and any password. Explain to yourself why that worked: what did the SQL sentence turn into?

### Part B: fix it one hole at a time

Copy the app to `login_mine.py`. Fix one hole, run `python3 check.py login_mine.py`, and only then move on.

| # | Hole | The rule to follow | Source |
|---|---|---|---|
| 1 | Your name becomes part of the SQL | Send values separately with `?`, never by gluing strings | [OWASP SQL injection](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html) [KNOWN] |
| 2 | Passwords are stored as plain text | A slow, salted password hash. Argon2id is first choice; scrypt with N=2^17, r=8, p=1 is the next one and is built into Python | [OWASP password storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) [KNOWN] |
| 3 | Any password is accepted | At least 15 characters when a password is the only lock, block common ones, and don't demand symbols | [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html#length) [KNOWN] |
| 4 | Unlimited guesses | Slow down repeated failures. NIST's hard ceiling is 100 in a row for one account | [NIST throttling](https://pages.nist.gov/800-63-4/sp800-63b.html#throttle) [KNOWN] |
| 5 | "No such user" tells attackers who has an account | Same message, same status and about the same time either way | [OWASP authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html) [KNOWN] |
| 6 | Session numbers count up, and logging out only forgets the cookie | A long random token, deleted on the server at logout | [OWASP sessions](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) [KNOWN] |
| 7 | The cookie has no protection | `HttpOnly`, `Secure` and `SameSite` | [OWASP sessions](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) [KNOWN] |
| 8 | A saved note can run as code in the page | Escape text when you put it in a page: `html.escape` | [OWASP XSS prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html) [KNOWN] |

Stuck on number 5? If the name doesn't exist, the app skips the slow hash and answers faster. Do the slow work anyway.

### Part C: argue with the answer

1. Compare yours with `login_fixed.py`. Where did you choose differently, and is yours worse or just different?
2. Run `python3 test_check.py`. It reopens each hole in the fixed version and confirms the checker notices. This is how you test a test.
3. Ask an AI tool to write a login from a one-line prompt, then review it against the table. Count what it missed.

## Limits

Passing all 8 checks doesn't make this safe for real users. It has no password reset, second factor, HTTPS setup, leaked-password list or logging, and it forgets its limits when it restarts. The guess limit counts by name and address, so an attacker with many addresses gets more tries. Real apps should use a maintained login library, or passkeys. This lab shows you what those do for you.

We ran it on 2026-12-22 with Python 3.11 on an Apple Silicon Mac: the broken app shows 8 open, the fixed one shows 0, and each reopened hole is caught by its own check. [KNOWN]

## Check yourself

- Why is a fast hash like SHA-256 a bad way to store passwords, even with a salt?
- Hole 4 has a trap: if you lock the account after 10 failures, what can an attacker now do to the owner?
- `HttpOnly` doesn't stop hole 8. What does it stop?

## Write-up

Your list from step A2 next to the real 8, the one you missed, and the fix you're proudest of, in your own words. This one is worth putting on GitHub: "I found and fixed 8 login flaws, and here's the test that proves it."

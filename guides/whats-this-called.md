# What's this security problem called?

You can't look up a fix until you know the name. Find what you're seeing, learn the name, try the first move, then read the source.

Sources checked 2026-12-22.

## Accounts and passwords

### Changing the number in the link shows someone else's stuff

**This is called broken object level authorization, also called IDOR.** The app checks that you are logged in but not that the item is yours. Check ownership on the server for every single item. Hard-to-guess IDs help a little and do not replace the check.

Read: [OWASP cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/9b44ea2c3c0cda4ae91bfb46874151cdf60c2dd0/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.md), [OWASP testing guide](https://github.com/OWASP/wstg/blob/075d570981ca1f5be1bf27aec6b0d359b957bdf1/document/16-API_Testing/02-Broken_Object_Level_Authorization.md) [KNOWN]

### Someone keeps guessing passwords

**This is called brute force, or credential stuffing when the passwords are stolen ones.** Slow down repeated tries, watch for many accounts hit from one place, block known-leaked passwords and turn on multi-factor login.

Read: [OWASP cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/9b44ea2c3c0cda4ae91bfb46874151cdf60c2dd0/cheatsheets/Credential_Stuffing_Prevention_Cheat_Sheet.md), [MITRE ATT&CK](https://attack.mitre.org/techniques/T1110/004) [KNOWN]

### What should I save instead of the password itself

**This is called password hashing.** Store a slow, salted hash made for passwords. OWASP recommends Argon2id first.

Read: [OWASP cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/9b44ea2c3c0cda4ae91bfb46874151cdf60c2dd0/cheatsheets/Password_Storage_Cheat_Sheet.md) [KNOWN]

### The device still has the password it shipped with

**This is called default credentials.** Attackers try the factory list first. Change it before the device goes on the internet or any network you do not trust.

Read: [OWASP testing guide](https://github.com/OWASP/wstg/blob/075d570981ca1f5be1bf27aec6b0d359b957bdf1/document/08-Authentication/01-Default_Credentials.md), [CISA alert](https://www.cisa.gov/news-events/alerts/2013/06/24/risks-default-passwords-internet) [KNOWN]

### Someone used another person's login without the password

**This is called session hijacking.** The login cookie works like a key, so whoever has it is in. In session fixation, one version of this, the attacker plants the cookie before you log in. Mark it Secure and HttpOnly, and give a new session ID at login.

Read: [OWASP testing guide](https://github.com/OWASP/wstg/blob/075d570981ca1f5be1bf27aec6b0d359b957bdf1/document/10-Session_Management/03-Session_Fixation.md), [Project CodeGuard](https://github.com/cosai-oasis/project-codeguard/blob/219ab59b2eccf99f2763780dbbef90dceab097c6/skills/codeguard/references/session-management-and-cookies.md) [KNOWN]

## Websites

### Typing odd characters in a form breaks or empties the database

**This is called SQL injection.** Input was glued into a query. Use parameterized queries, where the database is told which part is data.

Read: [Project CodeGuard](https://github.com/cosai-oasis/project-codeguard/blob/219ab59b2eccf99f2763780dbbef90dceab097c6/skills/codeguard/references/input-validation-injection.md), [OWASP Top 10](https://github.com/OWASP/Top10/blob/3a31f35346c3f4e90f350395124382fa53af2afe/2025/docs/en/A05_2025-Injection.md) [KNOWN]

### Someone's comment runs code in my browser

**This is called cross-site scripting (XSS).** Text from a user was treated as part of the page. Encode it for the place it lands, and add a content security policy as a second layer.

Read: [OWASP cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/9b44ea2c3c0cda4ae91bfb46874151cdf60c2dd0/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.md), [OWASP cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/9b44ea2c3c0cda4ae91bfb46874151cdf60c2dd0/cheatsheets/Content_Security_Policy_Cheat_Sheet.md) [KNOWN]

### Another website submitted a form as me

**This is called cross-site request forgery (CSRF).** Your browser attached your login automatically. Use a secret token per form and SameSite cookies.

Read: [MDN](https://github.com/mdn/content/blob/c67af599f32b9df8bb049572d2b7e58736e15a5f/files/en-us/web/security/attacks/csrf/index.md), [OWASP cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/9b44ea2c3c0cda4ae91bfb46874151cdf60c2dd0/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.md) [KNOWN]

### The server can be told to fetch any address

**This is called server-side request forgery (SSRF).** An attacker points your server at things only it can reach. Allow only the addresses you need.

Read: [MDN](https://github.com/mdn/content/blob/c67af599f32b9df8bb049572d2b7e58736e15a5f/files/en-us/web/security/attacks/ssrf/index.md), [OWASP cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/9b44ea2c3c0cda4ae91bfb46874151cdf60c2dd0/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.md) [KNOWN]

### People can upload any kind of file

**This is called unrestricted file upload.** Allow only the types you need, rename files, limit size, and store them where they cannot run.

Read: [OWASP cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/9b44ea2c3c0cda4ae91bfb46874151cdf60c2dd0/cheatsheets/File_Upload_Cheat_Sheet.md), [OWASP testing guide](https://github.com/OWASP/wstg/blob/075d570981ca1f5be1bf27aec6b0d359b957bdf1/document/14-Business_Logic/08-Upload_of_Unexpected_File_Types.md) [KNOWN]

## Secrets, packages and AI

### I pushed a password or key to GitHub

**This is called a leaked secret.** Cancel the key and make a new one first, because deleting the commit does not un-leak it. Then add a scanner that blocks the next one.

Read: [OWASP cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/9b44ea2c3c0cda4ae91bfb46874151cdf60c2dd0/cheatsheets/Secrets_Management_Cheat_Sheet.md), [GitHub Docs](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository), [Microsoft engineering playbook](https://github.com/microsoft/code-with-engineering-playbook/blob/0bf3f2ca72e4524238958a0c325bb4170642acad/docs/CI-CD/dev-sec-ops/secrets-management/credential_scanning.md) [KNOWN]

### A package we installed turned out to be malicious

**This is called a supply chain attack.** Check your lockfile for the bad version, go back to a known safe one, and replace any passwords or keys that machine could reach. To lower the odds next time, pin exact versions, review new packages, and keep the list small.

Read: [OWASP cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/9b44ea2c3c0cda4ae91bfb46874151cdf60c2dd0/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.md), [Project CodeGuard](https://github.com/cosai-oasis/project-codeguard/blob/219ab59b2eccf99f2763780dbbef90dceab097c6/skills/codeguard/references/supply-chain-security.md), [CISA alert on the 2025 npm worm](https://www.cisa.gov/news-events/alerts/2025/09/23/widespread-supply-chain-compromise-impacting-npm-ecosystem) [KNOWN]

### This program can reach far more than it needs

**This is called missing least privilege.** Give it only the files, network and permissions its job needs, and run risky things in a sandbox.

Read: [OpenSSF guide](https://github.com/ossf/wg-best-practices-os-developers/blob/43f443af0ce43212ea37ce9b365060bc498def5a/docs/Secure-AI_ML-Driven-Software-Development.md), [Project CodeGuard](https://github.com/cosai-oasis/project-codeguard/blob/219ab59b2eccf99f2763780dbbef90dceab097c6/skills/codeguard/references/mcp-security.md) [KNOWN]

### The AI followed orders hidden in a web page

**This is called indirect prompt injection.** The model cannot reliably tell your instructions from text it reads. Treat what it reads as data, limit what it can do, and ask a person before anything risky.

Read: [OWASP Top 10](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/99f4395589bdbd120ae961f9cd179e79d7f9b27f/2_0_vulns/LLM01_PromptInjection.md), [OWASP cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/9b44ea2c3c0cda4ae91bfb46874151cdf60c2dd0/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.md) [KNOWN]

### The AI assistant can delete things it should only read

**This is called excessive agency.** Remove tools and permissions it does not need, and require approval for actions that are hard to undo.

Read: [OWASP Top 10](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/99f4395589bdbd120ae961f9cd179e79d7f9b27f/2_0_vulns/LLM06_ExcessiveAgency.md), [OWASP cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/9b44ea2c3c0cda4ae91bfb46874151cdf60c2dd0/cheatsheets/AI_Agent_Security_Cheat_Sheet.md) [KNOWN]

## Attackers inside

### It comes back every time I restart

**If it is malware, this is called persistence.** The attacker set something to start with the computer or at login. Look at startup items, services and scheduled tasks for things you did not add.

Read: [MITRE ATT&CK](https://attack.mitre.org/tactics/TA0003/) [KNOWN: what it is; INFERRED: the first move]

### Bad traffic looks like normal browsing

**This is called command and control over web protocols.** Malware checks in using ordinary web traffic. Look for odd timing, rare destinations and programs that should not be online.

Read: [MITRE ATT&CK](https://attack.mitre.org/techniques/T1071/001) [KNOWN: what it is; INFERRED: the first move]

### An email looks real and wants me to log in

**This is called phishing.** Do not use the link; go to the site yourself. Passkeys help because each one only works on the real site it was made for.

Read: [MDN](https://github.com/mdn/content/blob/c67af599f32b9df8bb049572d2b7e58736e15a5f/files/en-us/web/security/attacks/phishing/index.md#passkeys), [Mozilla security guidelines](https://github.com/mozilla/infosec.mozilla.org/blob/92fca1d1b7414113c064ed4c5d8ff7d0441d8dd7/docs/guidelines/phishing.md#links) [KNOWN]

### Files are being copied out of the network

**This is called data exfiltration.** Watch for large or unusual uploads, and limit who can reach sensitive data in the first place.

Read: [MITRE ATT&CK](https://attack.mitre.org/tactics/TA0010/) [KNOWN: what it is; INFERRED: the first move]

## Where this came from

Opened 2026-12-22. The GitHub links point to the exact version we read, so they do not change. Links to other sites show whatever is live now. The advice is our short summary of the linked page. The match between a symptom and a name is our judgment, and one symptom can have more than one cause. [INFERRED] Problems that are not about security are in the [software atlas version](https://github.com/zaxpointx/software-engineering-atlas/blob/main/guides/whats-this-called.md).

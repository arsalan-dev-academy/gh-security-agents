# Git Security Agents: Fix a Vulnerable Repo

This repo holds a small Flask app with security problems **built in on purpose**. Your job is to fork it, turn on GitHub's free security tools, and use them to find and fix each problem.

| Problem | Tool that catches it | Guide |
|---|---|---|
| A secret pushed in a commit | Push protection | [guides/PushProtection.md](guides/PushProtection.md) |
| An outdated package, `requests==2.19.0` | Dependabot | [guides/Dependabot.md](guides/Dependabot.md) |
| A SQL injection in `app.py` | CodeQL | [guides/CodeQL.md](guides/CodeQL.md) |
| Direct pushes to `main` | Rulesets | [guides/Rulesets.md](guides/Rulesets.md) |

> **Warning:** don't deploy this app or copy its code into a real project.

## Get Started

1. Click **Fork** at the top of this page. Choose your account as the owner, leave **Copy the `main` branch only** ticked, and click **Create fork**.
2. In your fork, click **Code**, copy the HTTPS URL, and clone it:

   ```bash
   git clone https://github.com/your-username/gh-security-agents.git
   cd gh-security-agents
   ```

3. Run `git remote -v`. Both lines should show **your** username.

Then work through the guides in the order in the table above. Do everything in **your fork**, not in this repo.

## Run the App

You need Python 3.

```bash
python3 -m venv .venv            # Windows: python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
flask --app app run
```

Then open:
- `http://127.0.0.1:5000/user?name=alice`: returns alice only.
- `http://127.0.0.1:5000/user?name=' OR '1'='1`: returns **every** user. That's the SQL injection. After you fix it with the CodeQL guide, this returns nobody.

Stop the app with **Ctrl+C**, then run `deactivate`.

## Files

- [app.py](app.py): one-route Flask app with a SQL injection
- [requirements.txt](requirements.txt): dependencies, with an outdated `requests`
- [.gitignore](.gitignore): keeps `.env` files and virtual environments out of the repo
- [guides/](guides/): one short guide per security tool

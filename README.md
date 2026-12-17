# Git Security Agents: Fix a Vulnerable Repo

This repo contains a small Flask web app with **four deliberate security problems**. The exercise uses GitHub's free security tools to find and fix each one.

No Flask or Python knowledge is needed: the tools find the problems, and the guides give the steps.

> **Warning:** this code is insecure by design. Don't deploy it or reuse it in a real project.

## What You'll Fix

| The problem | The tool that catches it | Guide |
|---|---|---|
| A secret token about to be pushed | Push protection | [Push Protection](guides/PushProtection.md) |
| An outdated package with known vulnerabilities | Dependabot | [Dependabot](guides/Dependabot.md) |
| A SQL injection in `app.py` | CodeQL | [CodeQL](guides/CodeQL.md) |
| Anyone can push straight to `main` | Rulesets | [Rulesets](guides/Rulesets.md) |

Complete the guides **in this order**. Each takes about 10 minutes.

## Before You Start

Requirements:
- A GitHub account
- Git installed (check with `git --version`)
- Basic Git: committing and pushing

## Get Your Own Copy

This repo's settings can't be changed by students, so the first step is to **fork** it: create a copy in your own GitHub account.

1. Click **Fork** at the top of this page.
2. Choose your account as the owner, leave **Copy the `main` branch only** ticked, and click **Create fork**.
3. In your fork, click **Code** and copy the HTTPS URL. Then clone it:

   ```bash
   git clone https://github.com/your-username/gh-security-agents.git
   cd gh-security-agents
   ```

4. Check the clone is connected to your fork:

   ```bash
   git remote -v
   ```

   Both lines should show **your** username.

Next, start with the [Push Protection](guides/PushProtection.md) guide. Make all changes in **your fork**, not in this repo.

## Optional: See the Bug in Action

Running the app isn't required for the guides. With Python 3 installed, it shows the SQL injection working:

```bash
python3 -m venv .venv            # Windows: python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
flask --app app run
```

Then open in a browser:
- `http://127.0.0.1:5000/user?name=alice` returns one user.
- `http://127.0.0.1:5000/user?name=' OR '1'='1` returns **every** user: this is the SQL injection. After the CodeQL guide's fix, it returns no users.

Stop the app with **Ctrl+C**, then run `deactivate`.

## What's in the Repo

- [app.py](app.py): the web app, with a SQL injection
- [requirements.txt](requirements.txt): the packages it uses, including an outdated one
- [.gitignore](.gitignore): keeps secret files like `.env` out of Git
- [guides/](guides/): one short guide per tool

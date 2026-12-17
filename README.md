# Git Security Agents: Securing a GitHub Repo

## Session Overview

This repo holds a small Flask app that is **insecure on purpose**. You'll fork it, turn on GitHub's free security features, and watch each one catch a problem:

| Feature | What it catches | Where you see it |
|---|---|---|
| Push protection | A token in a commit | The `git push` error |
| Dependabot | `requests==2.19.0`, an outdated package | **Security → Dependabot**, and its pull request |
| CodeQL | A SQL injection in `app.py` | **Security → Code scanning** |
| Rulesets | A direct push to `main` | The `git push` error |

It takes about 45 minutes. Work through the parts in order.

> **Warning:** don't deploy this app or copy its code into a real project.

## Prerequisites

- A GitHub account
- Git installed (check with `git --version`)
- Basic Git: commit and push
- Python 3, only for the optional part at the end

## Part 1: Fork the Repo

A fork is your own copy of this repo, where you can change the settings.

1. At the top of this page, click **Fork**.
2. Under **Owner**, choose your account. Keep the name `gh-security-agents`.
3. Leave **Copy the `main` branch only** ticked.
4. Click **Create fork**.

The top-left should now say **your-username / gh-security-agents**. **Do everything from here on in your fork.**

## Part 2: Turn On the Security Features

Forks don't copy security settings, so everything starts switched off.

1. In your fork, go to **Settings → Advanced Security**.
2. Click **Enable** for:
   - **Dependency graph**
   - **Dependabot alerts**
   - **Dependabot security updates**
   - **Secret Protection** and **Push protection**
3. Next to **CodeQL analysis**, click **Set up → Default → Enable CodeQL**.
4. Open the **Actions** tab. If workflows are disabled on your fork, click the button to enable them, or CodeQL won't run.

The first scans take a few minutes. You'll see the results in Parts 5 and 6.

## Part 3: Clone Your Fork

1. In your fork, click **Code**, choose **HTTPS** and copy the URL.
2. In a terminal:

   ```bash
   git clone https://github.com/your-username/gh-security-agents.git
   cd gh-security-agents
   git remote -v
   ```

3. Both lines from `git remote -v` must show **your** username. If they show `arsalan-dev-academy`, you cloned the original: delete the folder and clone your fork.

## Part 4: Push Protection Blocks a Secret

Push protection rejects pushes containing known secret formats. You need a real-format token, so make a harmless one.

**Create a throwaway token**
1. On GitHub, go to your profile picture → **Settings → Developer settings → Personal access tokens → Tokens (classic) → Generate new token (classic)**.
2. Note: `push protection test`. Expiration: the shortest option. **Tick no scopes.**
3. Click **Generate token** and copy it (it starts with `ghp_`).

**Try to push it**
1. Create `config.py` containing:

   ```python
   GITHUB_TOKEN = "ghp_paste-your-token-here"
   ```

2. Run:

   ```bash
   git add config.py
   git commit -m "Add config"
   git push
   ```

3. The push is **rejected**. The error names the secret type, commit and file. Don't use the bypass link.

**Remove it from your history**

The token is still in your commit, so pushing again would fail. Undo the commit, delete the file and check:

```bash
git reset HEAD~1      # undo the last commit, keep the files
rm config.py          # Windows Command Prompt: del config.py
git status            # should show nothing to commit
```

**Delete the token** under **Developer settings → Personal access tokens → Tokens (classic)**.

> If a real secret ever reaches GitHub, **revoke it and make a new one**. Deleting it from the code isn't enough.

## Part 5: Dependabot Fixes a Vulnerable Package

1. In your fork, go to **Security → Dependabot**. Open a `requests` alert and note its severity and the fixed version. If there are no alerts yet, wait a few minutes.
2. In **Pull requests**, open Dependabot's PR, named like **Bump requests from 2.19.0 to 2.33.0**.
3. Check **Files changed**: one line in `requirements.txt`.
4. Click **Merge pull request → Confirm merge**. The alerts close.
5. Update your computer:

   ```bash
   git pull
   ```

## Part 6: CodeQL Finds a SQL Injection

**Find the alert**
1. In **Actions**, wait for the **CodeQL** run to finish.
2. Go to **Security → Code scanning** and open **SQL query built from user-controlled sources**.
3. Click **Show paths**. The user's input, `request.args.get("name", "")`, flows into `get_db().execute(query)` without being made safe. Visiting `/user?name=' OR '1'='1` would return every user.

**Fix it in a pull request**
1. Create a branch:

   ```bash
   git switch -c fix-sql
   ```

2. In `app.py`, replace:

   ```python
   query = f"SELECT name FROM users WHERE name = '{name}'"
   rows = get_db().execute(query).fetchall()
   ```

   with a parameterised query, where `?` keeps the input as data and never SQL:

   ```python
   query = "SELECT name FROM users WHERE name = ?"
   rows = get_db().execute(query, (name,)).fetchall()
   ```

3. Commit and push the branch:

   ```bash
   git add app.py
   git commit -m "Use a parameterised query"
   git push -u origin fix-sql
   ```

4. On GitHub, click **Compare & pull request**. **Make sure the base repository is your fork**, not `arsalan-dev-academy/gh-security-agents`. Click **Create pull request**.
5. When the **CodeQL** check passes, click **Merge pull request → Confirm merge**. The alert closes after the next scan of `main`.
6. Update your computer:

   ```bash
   git switch main
   git pull
   ```

> **Optional:** before fixing it, try **Generate fix** on the alert. That's Copilot Autofix, free on public repos.

## Part 7: A Ruleset Protects `main`

**Create the ruleset**
1. Go to **Settings → Rules → Rulesets → New ruleset → New branch ruleset**.
2. Name: `protect-main`. Enforcement status: **Active**.
3. **Target branches → Add target → Include default branch**.
4. Tick **Restrict deletions**, **Require a pull request before merging** (leave **Required approvals** at 0, since you can't approve your own PR) and **Block force pushes**.
5. Click **Create**.

**Test it**
1. Add a line to the end of `README.md`, then:

   ```bash
   git switch main
   git add README.md
   git commit -m "Test direct push"
   git push
   ```

2. The push is **rejected** with `GH013: Repository rule violations found`.
3. Move the commit onto a branch and push that instead:

   ```bash
   git switch -c readme-test
   git push -u origin readme-test
   ```

4. Open a pull request (base: **your fork**) and merge it.
5. Reset your local `main` to match GitHub:

   ```bash
   git switch main
   git fetch origin
   git reset --hard origin/main
   ```

> **Try next:** edit the ruleset, tick **Require status checks to pass** and add **CodeQL**, so pull requests with new security problems can't be merged.

## Optional: Run the App

Do this **before Part 6** to see the injection work. You need Python 3.

```bash
python3 -m venv .venv            # Windows: python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
flask --app app run
```

Then visit:
- `http://127.0.0.1:5000/user?name=alice`: returns alice only.
- `http://127.0.0.1:5000/user?name=' OR '1'='1`: returns every user before the fix, and nobody after it.

Stop the app with **Ctrl+C**, then run `deactivate`.

## Clean Up

- Check the `push protection test` token is deleted.

## Troubleshooting

| Problem | Fix |
|---|---|
| Push says permission denied or 403 | You're pushing to the original repo. `git remote -v` must show your username. |
| Token push wasn't blocked | Check Secret Protection and push protection are on, and the token is a real `ghp_` one. |
| No Dependabot alerts or PR | Check all three Dependabot settings are on, then wait a few minutes. |
| No CodeQL alert | Enable workflows in the **Actions** tab, then wait for the CodeQL run. |
| PR opened on the Academy's repo | Close it and open a new one with your fork as the base. |
| `git pull` says "divergent branches" | Run `git fetch origin` then `git reset --hard origin/main`. |

## Session Files

- [app.py](app.py): one-route Flask app with a SQL injection
- [requirements.txt](requirements.txt): dependencies, with an outdated `requests`
- [.gitignore](.gitignore): keeps `.env` files and virtual environments out of the repo

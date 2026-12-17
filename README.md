# Git Security Agents: Securing a GitHub Repo

## Session Overview

This repo holds a small Flask app that is **insecure on purpose**. In this walkthrough you make your own copy of it, switch on GitHub's free security features, and watch each one catch a different problem:

| Feature | What it catches here | Where you see it |
|---|---|---|
| Push protection | A personal access token in a commit | The error message from `git push` |
| Dependabot | `requests==2.19.0`, an outdated package with known vulnerabilities | **Security → Dependabot**, and a pull request it opens |
| CodeQL code scanning | A SQL injection in `app.py` | **Security → Code scanning**, and on your pull request |
| Rulesets | A direct push to `main` | The error message from `git push` |

You will learn how to:
- Fork a repo and turn on its security features
- Stop a secret from being pushed, and remove it from your commit history
- Read a Dependabot alert and merge its fix
- Trace a CodeQL alert from user input to the vulnerable line, and fix it in a pull request
- Protect `main` with a branch ruleset

The whole walkthrough takes about 45–60 minutes. Each part builds on the one before, so work through them in order.

> **Warning:** this app is insecure on purpose. Run it only on your own machine, and don't deploy it or copy its code into a real project.

## Prerequisites

- A GitHub account
- Git installed on your computer. Check by running `git --version` in a terminal.
- Basic Git: you've made a commit and pushed it before
- Python 3, **only** if you want to run the app in the optional part at the end

### Words used in this guide

- **Repo (repository):** a project folder that Git tracks, including its full history.
- **Fork:** your own copy of someone else's repo, stored in your GitHub account. You can change it freely without affecting the original.
- **Clone:** a copy of a repo downloaded to your computer.
- **Commit:** a saved snapshot of your changes, with a message describing them.
- **Push:** sending your commits from your computer up to GitHub.
- **Branch:** a separate line of work. `main` is the default branch.
- **Pull request (PR):** a request to merge the changes on one branch into another. It's where checks run and changes get reviewed.

## Part 1: Fork the Repo

You can't change security settings on this repo, because it belongs to the Academy. A fork gives you your own copy where you're the owner.

1. At the top of this repo's page on GitHub, click **Fork**.
2. Under **Owner**, choose your own GitHub account.
3. Leave **Repository name** as `gh-security-agents`.
4. Leave **Copy the `main` branch only** ticked. Everything you need is on `main`.
5. Click **Create fork**.

You're now on your fork. Check the top-left of the page: it should say **your-username / gh-security-agents**, with *forked from arsalan-dev-academy/gh-security-agents* underneath. From here on, **do everything on your fork, not on the original.**

## Part 2: Turn On the Security Features

Security settings are **not copied** when you fork a repo. Every feature starts switched off on your fork, so you need to turn them on.

1. On your fork, click **Settings** (the last tab along the top).
2. In the left sidebar, under **Security**, click **Advanced Security**.
3. Turn on each of these by clicking **Enable** next to it:
   - **Dependency graph** (Dependabot needs this to know what your project uses)
   - **Dependabot alerts**
   - **Dependabot security updates**
   - **Secret Protection**, then **Push protection** (if push protection appears as its own option)
4. Find **CodeQL analysis** and click **Set up → Default**. In the pop-up, click **Enable CodeQL**.
5. Click the **Actions** tab at the top of your fork. If you see a message that workflows aren't running on this fork, click the green button to enable them. CodeQL runs as a GitHub Action, so it won't start otherwise.

Leave this running in the background. Dependabot and CodeQL need a few minutes to do their first scans, and you'll come back to their results in Parts 5 and 6.

## Part 3: Clone Your Fork

Now download your fork to your computer.

1. On your fork's main page, click the green **Code** button, make sure **HTTPS** is selected, and copy the URL. It looks like `https://github.com/your-username/gh-security-agents.git`.
2. In a terminal, go to the folder where you keep projects, then run:

   ```bash
   git clone https://github.com/your-username/gh-security-agents.git
   cd gh-security-agents
   ```

   `git clone` downloads the repo into a new folder, and `cd` moves you into it.

3. Check that Git will push to **your fork**, not the Academy's repo:

   ```bash
   git remote -v
   ```

   Both lines should show **your** username. If they show `arsalan-dev-academy`, you cloned the original by mistake: delete the folder and repeat step 1 from your fork's page.

### What's in the repo

- [app.py](app.py): a one-route Flask app. Visiting `/user?name=alice` looks up a user in a small database. The lookup is built by pasting the user's input straight into a SQL query, which is the SQL injection.
- [requirements.txt](requirements.txt): the packages the app needs. `requests==2.19.0` is pinned to an old version with known vulnerabilities.
- [.gitignore](.gitignore): tells Git which files never to commit, such as `.env` files that hold secrets.

## Part 4: Push Protection Blocks a Secret

Push protection checks every push for known secret formats, such as GitHub tokens and AWS keys, and rejects the push before the secret reaches GitHub.

To trigger it you need a token in a real format, so you'll create a harmless one: no permissions, short expiry, deleted at the end.

### Create a throwaway token

1. On GitHub, click your profile picture (top right) → **Settings**.
2. At the bottom of the left sidebar, click **Developer settings**.
3. Click **Personal access tokens → Tokens (classic)**, then **Generate new token → Generate new token (classic)**.
4. Under **Note**, type `push protection test`.
5. Under **Expiration**, choose the shortest option available.
6. **Don't tick any scopes.** A token with no scopes can't do anything.
7. Click **Generate token** and copy it. It starts with `ghp_`.

### Commit it and try to push

1. In the `gh-security-agents` folder, create a file called `config.py` containing this line, with your token pasted in:

   ```python
   GITHUB_TOKEN = "ghp_paste-your-token-here"
   ```

2. Stage, commit and push it:

   ```bash
   git add config.py
   git commit -m "Add config"
   git push
   ```

   - `git add` puts the file into the next commit.
   - `git commit` saves the snapshot on your computer.
   - `git push` sends it to GitHub.

3. The push is **rejected**. Read the error: it names the secret type (**GitHub Personal Access Token**), the commit and the file and line it's on (`config.py:1`). It also includes a link for bypassing the block. Don't use it.

### Remove the secret from your history

Your commit still contains the token, so pushing again would be blocked again. Deleting the file in a **new** commit doesn't help, because Git pushes every commit, including the one with the token. You need to undo the commit itself:

```bash
git reset HEAD~1
```

This undoes your last commit but keeps your files as they are. `HEAD~1` means "the commit before the latest one".

Now delete the file and check that everything is clean:

```bash
rm config.py          # on Windows Command Prompt: del config.py
git status
git log --oneline
```

`git status` should say there's nothing to commit, and `git log --oneline` should no longer show the "Add config" commit.

### Delete the token

Go back to **Settings → Developer settings → Personal access tokens → Tokens (classic)** and delete the `push protection test` token.

> **Key lesson:** if a real secret ever reaches GitHub, deleting it from the code isn't enough. Assume someone has seen it: **revoke it and create a new one.**

## Part 5: Dependabot Finds a Vulnerable Package

Dependabot reads `requirements.txt`, checks each package version against GitHub's database of known vulnerabilities, and opens a pull request to fix what it finds.

1. On your fork, click the **Security** tab, then **Dependabot** in the left sidebar.
2. You should see one or more alerts for `requests`. If the list is empty, wait a few minutes and refresh.
3. Click an alert and read it:
   - what the vulnerability is and how severe it is,
   - which versions are affected,
   - which version fixes it.
4. Click the **Pull requests** tab. Dependabot has opened a PR called something like **Bump requests from 2.19.0 to 2.33.0** (the exact version may be newer).
5. Open the PR and click **Files changed**. The only change is one line in `requirements.txt`.
6. Click the **Conversation** tab, then **Merge pull request → Confirm merge**.
7. Back in **Security → Dependabot**, the `requests` alerts are now closed.

The merge happened on GitHub, so your computer doesn't have it yet. Download it with:

```bash
git pull
```

Open `requirements.txt` and check that it now shows the newer version.

## Part 6: CodeQL Finds a SQL Injection

CodeQL treats your code as data. It follows user input through the program and flags it if the input reaches something dangerous, like a SQL query, without being made safe first.

### Find the alert

1. On your fork, click the **Actions** tab. You should see a **CodeQL** run with a green tick. If it's still running, wait for it to finish.
2. Click **Security → Code scanning**. You should see an alert called **SQL query built from user-controlled sources**.
3. Click the alert. CodeQL highlights the problem in `app.py`:
   - **Source:** `request.args.get("name", "")` reads `name` from the web address, so a visitor controls it.
   - **Sink:** `get_db().execute(query)` runs the query, which has that input pasted inside it.

   Click **Show paths** to see each step the input takes from source to sink.

Why it's dangerous: if someone visits `/user?name=' OR '1'='1`, the query becomes `SELECT name FROM users WHERE name = '' OR '1'='1'`. Because `'1'='1'` is always true, the query returns **every** user instead of one.

### Fix it on a branch and open a pull request

Fixes go on a separate branch, so they can be checked before reaching `main`.

1. Create a branch and switch to it:

   ```bash
   git switch -c fix-sql
   ```

2. Open `app.py` and replace these two lines:

   ```python
   query = f"SELECT name FROM users WHERE name = '{name}'"
   rows = get_db().execute(query).fetchall()
   ```

   with:

   ```python
   query = "SELECT name FROM users WHERE name = ?"
   rows = get_db().execute(query, (name,)).fetchall()
   ```

   The `?` is a placeholder. The database fills it in with `name` **as a value**, so whatever the user types is only ever treated as a name to search for, never as part of the SQL command. This is called a **parameterised query**.

3. Commit the fix and push the new branch:

   ```bash
   git add app.py
   git commit -m "Use a parameterised query"
   git push -u origin fix-sql
   ```

   `-u origin fix-sql` creates the branch on GitHub and links it to your local branch, so next time a plain `git push` is enough.

4. On GitHub, a yellow banner appears: **fix-sql had recent pushes**. Click **Compare & pull request**.
5. **Check the base repository.** At the top of the form, make sure the base repository is **your fork** (`your-username/gh-security-agents`), not `arsalan-dev-academy/gh-security-agents`. If it shows the Academy's repo, change it. Then click **Create pull request**.
6. Scroll down to the checks section and watch the **CodeQL** check run on your pull request. When it passes, click **Merge pull request → Confirm merge**.
7. Back in **Security → Code scanning**, the alert closes after CodeQL rescans `main`. This can take a few minutes.

Bring your computer up to date:

```bash
git switch main
git pull
```

> **Optional:** before fixing it yourself, look for a **Generate fix** button on the alert. That's Copilot Autofix, which suggests a code change for you to review. It's free on public repos.

## Part 7: A Ruleset Protects `main`

So far, anyone with write access could push straight to `main` and skip every check. A ruleset makes pull requests compulsory.

### Create the ruleset

1. On your fork, click **Settings**. In the left sidebar, under **Code and automation**, click **Rules → Rulesets**.
2. Click **New ruleset → New branch ruleset**.
3. **Ruleset name:** `protect-main`.
4. **Enforcement status:** **Active**.
5. Under **Target branches**, click **Add target → Include default branch**.
6. Under **Branch rules**, make sure these are ticked:
   - **Restrict deletions**
   - **Require a pull request before merging.** Leave **Required approvals** at **0**: GitHub doesn't let you approve your own pull request, so any higher number would block you on your own fork.
   - **Block force pushes**
7. Click **Create**.

### Test it

1. Make a small change on `main`. For example, add a line at the end of `README.md` such as `Testing the ruleset.`
2. Commit it and try to push straight to `main`:

   ```bash
   git switch main
   git add README.md
   git commit -m "Test direct push"
   git push
   ```

3. The push is **rejected** with `GH013: Repository rule violations found`, and the message explains that changes must be made through a pull request.

### Put your commit on a branch instead

Your commit is safe on your computer. Move it onto a new branch and send it the proper way:

```bash
git switch -c readme-test
git push -u origin readme-test
```

Open a pull request from `readme-test` the same way as in Part 6, again checking that the base repository is your fork, then merge it.

Finally, line your local `main` up with GitHub's:

```bash
git switch main
git fetch origin
git reset --hard origin/main
```

`git fetch` downloads the latest state from GitHub. `git reset --hard origin/main` makes your local `main` exactly match it, which throws away the rejected commit. That's safe here because the same change is now on `main` through your pull request.

> **Try next:** edit the ruleset, tick **Require status checks to pass**, and add **CodeQL**. Now a pull request with a new security problem can't be merged until it's fixed.

## Optional: Run the App on Your Computer

This lets you try the SQL injection yourself. Run it **before Part 6** to see the attack work; after Part 6 your copy is fixed and the attack returns nothing. You need Python 3.

1. In the `gh-security-agents` folder, create a virtual environment. This is a private folder for this project's packages, so they don't mix with anything else on your computer:

   ```bash
   python3 -m venv .venv
   ```

   On Windows, use `python` instead of `python3`.

2. Activate it:

   ```bash
   source .venv/bin/activate       # macOS or Linux
   .venv\Scripts\activate          # Windows
   ```

   Your terminal prompt now starts with `(.venv)`.

3. Install the packages listed in `requirements.txt`:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the app:

   ```bash
   flask --app app run
   ```

5. In your browser, visit:
   - `http://127.0.0.1:5000/user?name=alice` returns only alice.
   - `http://127.0.0.1:5000/user?name=' OR '1'='1` returns **every** user before the fix, and nobody after it.

6. Stop the app with **Ctrl+C**, and leave the virtual environment with `deactivate`.

The `.venv` folder is listed in `.gitignore`, so Git won't try to commit it.

## Clean Up

- Make sure the `push protection test` token is deleted (**Settings → Developer settings → Personal access tokens**).
- Keep your fork as a reference, or delete it: on your fork, go to **Settings**, scroll to **Danger Zone** and click **Delete this repository**.

## Troubleshooting

| Problem | What to check |
|---|---|
| `git push` says permission denied, or error 403 | You're pushing to the Academy's repo instead of your fork. Run `git remote -v`: both lines should show your username. |
| The token push wasn't blocked | **Settings → Advanced Security**: check that Secret Protection and push protection are on. The token must be a real one starting with `ghp_`, not one you typed yourself. |
| No Dependabot alerts or pull request | Check that the dependency graph, Dependabot alerts and Dependabot security updates are all on, then wait a few minutes. |
| No CodeQL alert | Check the **Actions** tab. If workflows are disabled on your fork, enable them, then wait for the CodeQL run to finish. |
| A pull request opened on the Academy's repo | You picked the wrong base repository. Close that pull request and open a new one with **your fork** as the base. |
| `git pull` says "divergent branches" | Your local `main` has a commit GitHub doesn't. If it's the rejected test commit from Part 7, run `git fetch origin` then `git reset --hard origin/main`. |

## Session Files

- Demo app: [app.py](app.py), a one-route Flask app with a SQL injection
- Dependencies: [requirements.txt](requirements.txt), with an outdated `requests`
- Git ignore rules: [.gitignore](.gitignore), which keeps `.env` files and virtual environments out of the repo

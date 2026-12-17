# Push Protection

Blocks a push that contains a known type of secret, such as a GitHub token, before it reaches GitHub.

## Turn It On

In your fork, go to **Settings → Advanced Security** and enable **Secret Protection** and **Push protection**.

## What to Do

1. Create a harmless test token: profile picture → **Settings → Developer settings → Personal access tokens → Tokens (classic) → Generate new token (classic)**. Name it `push protection test`, pick the shortest expiry, tick **no scopes**, and copy it.
2. Create `config.py` containing:

   ```python
   GITHUB_TOKEN = "ghp_paste-your-token-here"
   ```

3. Commit and push:

   ```bash
   git add config.py
   git commit -m "Add config"
   git push
   ```

4. Undo the commit and delete the file:

   ```bash
   git reset HEAD~1
   rm config.py          # Windows Command Prompt: del config.py
   ```

5. Delete the test token under **Personal access tokens → Tokens (classic)**.

## What to Expect

- At step 3, the push is **rejected**. The error names the secret type, the commit and the file. Don't use the bypass link.
- After step 4, `git status` shows nothing to commit: the token is gone from your history.

> If a real secret ever reaches GitHub, **revoke it and make a new one**. Deleting it from the code isn't enough.

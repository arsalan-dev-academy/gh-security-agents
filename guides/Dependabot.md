# Dependabot

Checks the packages your project uses for known vulnerabilities, and opens pull requests to update them.

## Turn It On

In your fork, go to **Settings → Advanced Security** and enable **Dependency graph**, **Dependabot alerts** and **Dependabot security updates**.

## What to Do

1. Go to **Security → Dependabot** and open a `requests` alert.
2. Go to **Pull requests** and open Dependabot's pull request.
3. Check **Files changed**, then click **Merge pull request → Confirm merge**.
4. Update your computer:

   ```bash
   git pull
   ```

## What to Expect

- After a few minutes, alerts appear for `requests` 2.19.0, each showing its severity and the version that fixes it.
- Dependabot's pull request is named like **Bump requests from 2.19.0 to 2.33.0**, and changes one line in `requirements.txt`.
- After you merge it, the alerts close.

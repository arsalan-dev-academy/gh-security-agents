# CodeQL

Scans your code for vulnerabilities by tracing how user input flows through it.

## Turn It On

1. In your fork, go to **Settings → Advanced Security**. Next to **CodeQL analysis**, click **Set up → Default → Enable CodeQL**.
2. Open the **Actions** tab. If workflows are disabled on your fork, click the button to enable them.

## What to Do

1. When the **CodeQL** run in **Actions** has finished, go to **Security → Code scanning** and open the alert. Click **Show paths**.
2. Create a branch:

   ```bash
   git switch -c fix-sql
   ```

3. In `app.py`, replace:

   ```python
   query = f"SELECT name FROM users WHERE name = '{name}'"
   rows = get_db().execute(query).fetchall()
   ```

   with:

   ```python
   query = "SELECT name FROM users WHERE name = ?"
   rows = get_db().execute(query, (name,)).fetchall()
   ```

4. Commit and push the branch:

   ```bash
   git add app.py
   git commit -m "Use a parameterised query"
   git push -u origin fix-sql
   ```

5. On GitHub, click **Compare & pull request**. **Check the base repository is your fork**, then click **Create pull request**.
6. When the CodeQL check passes, merge the pull request, then update your computer:

   ```bash
   git switch main
   git pull
   ```

## What to Expect

- At step 1, there's an alert called **SQL query built from user-controlled sources**. The path shows `request.args.get("name", "")` flowing into `get_db().execute(query)`.
- At step 6, a **CodeQL** check runs on your pull request and passes.
- A few minutes after merging, the alert closes.

> **Optional:** before step 2, try **Generate fix** on the alert. That's Copilot Autofix, free on public repos.

# Rulesets

Set rules for a branch, such as requiring a pull request before anything reaches `main`.

## Turn It On

1. In your fork, go to **Settings → Rules → Rulesets → New ruleset → New branch ruleset**.
2. Name: `protect-main`. Enforcement status: **Active**.
3. **Target branches → Add target → Include default branch**.
4. Tick **Restrict deletions**, **Require a pull request before merging** (leave **Required approvals** at 0, since you can't approve your own pull request) and **Block force pushes**.
5. Click **Create**.

## What to Do

1. Add a line to the end of `README.md`, then try to push it straight to `main`:

   ```bash
   git switch main
   git add README.md
   git commit -m "Test direct push"
   git push
   ```

2. Move the commit onto a branch and push that instead:

   ```bash
   git switch -c readme-test
   git push -u origin readme-test
   ```

3. Open a pull request (base: **your fork**) and merge it.
4. Reset your local `main` to match GitHub:

   ```bash
   git switch main
   git fetch origin
   git reset --hard origin/main
   ```

## What to Expect

- At step 1, the push is **rejected** with `GH013: Repository rule violations found`.
- At step 2, the branch pushes normally, and your change reaches `main` through the pull request.

> **Try next:** edit the ruleset, tick **Require status checks to pass** and add **CodeQL**, so pull requests with new security problems can't be merged.

# Push to GitHub

Do NOT run these commands until Vedant logs in. `gh` is not logged in on this machine, so the push needs his one time login.

## Step 1: log in (Vedant, one time)

```bash
gh auth login
```

Follow the prompts in the terminal. Use his GitHub account.

## Step 2: create the repo and push

Run these from inside the `linkedin-fleet-skill` folder:

```bash
gh repo create linkedin-fleet --public --source=. --remote=origin
git add .
git commit -m "Add LinkedIn fleet skill pack"
git push -u origin main
```

## Notes

- If the default branch is not `main`, use the branch name Git reports after the commit.
- If `gh repo create` says the repo already exists, skip creation and check the remote with `git remote -v` before pushing.
- Do not push credentials, `.env` files, or private notes. The `.gitignore` in this pack already excludes `.DS_Store`, `node_modules`, `.env`, `credentials`, and `__pycache__`.
- This file only documents the commands. It does not run them.

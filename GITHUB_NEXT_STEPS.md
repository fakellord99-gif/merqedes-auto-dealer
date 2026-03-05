# Push to GitHub — Next Steps

The repository is initialized and the initial commit is done. To upload to GitHub:

## Option A: GitHub CLI (if installed)

1. Open a **new** terminal (so `gh` is in PATH).
2. Log in (one time): `gh auth login`
3. From project root:

```powershell
cd d:\Kyrsach
gh repo create merqedes-auto-dealer --public --source=. --remote=origin --push
```

## Option B: Manual (create repo in browser)

1. Create a new repository on GitHub: https://github.com/new  
   - Name: **merqedes-auto-dealer**  
   - Visibility: **Public**  
   - Do **not** add README, .gitignore, or license (project already has them).

2. In the project folder run (replace `YOUR_USERNAME` with your GitHub username):

```powershell
cd d:\Kyrsach
git remote add origin https://github.com/YOUR_USERNAME/merqedes-auto-dealer.git
git push -u origin main
```

After push, your repo will be at: **https://github.com/YOUR_USERNAME/merqedes-auto-dealer**

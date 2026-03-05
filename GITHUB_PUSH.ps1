# Merqedes Auto Dealer - Push to GitHub
# Run this script after installing Git: https://git-scm.com/download/win
# Optional: GitHub CLI for one-command repo creation: https://cli.github.com/

Set-Location $PSScriptRoot

# Step 4: Initialize Git and initial commit
git init
git add .
git commit -m "Initial commit - Django Merqedes Auto Dealer project"

# Step 5: Create repo and push
# Option A: GitHub CLI (if installed: winget install GitHub.cli)
$gh = Get-Command gh -ErrorAction SilentlyContinue
if ($gh) {
    git branch -M main
    gh repo create merqedes-auto-dealer --public --source=. --remote=origin --push
} else {
    # Option B: Manual - create repo at https://github.com/new?name=merqedes-auto-dealer first
    git branch -M main
    $username = Read-Host "Enter your GitHub username"
    git remote add origin "https://github.com/$username/merqedes-auto-dealer.git"
    git push -u origin main
}

Write-Host "Done. Check your repo at https://github.com/YOUR_USERNAME/merqedes-auto-dealer"

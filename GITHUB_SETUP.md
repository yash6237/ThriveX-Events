# GitHub Deployment Guide - Step by Step

## Step 1: Download and Install Git

Since you need admin rights for Chocolatey, download Git directly:

1. Go to: https://git-scm.com/download/win
2. Click on **"Windows (64-bit) Portable VersionSelfExtractor"** or **"Windows (64-bit) Full Installer"**
3. Run the installer
4. Click **Next** for all defaults
5. Complete installation

## Step 2: Configure Git (After Installation)

Open PowerShell and run:
```powershell
git config --global user.name "Yash"
git config --global user.email "your-email@gmail.com"
```

## Step 3: Create GitHub Repository

1. Go to https://github.com/new
2. **Repository name:** `thrivex`
3. **Description:** `ThriveX - Event Expo Management`
4. **Privacy:** Public (or Private if you prefer)
5. **Do NOT** check "Initialize this repository with:"
6. Click **"Create repository"**

## Step 4: Initialize Git & Push Your Code

In PowerShell, navigate to your project:
```powershell
cd C:\Users\Yash\OneDrive\Desktop\ThriveX\ThirveX.py
```

Then run these commands:
```powershell
git init
git add .
git commit -m "Initial commit: ThriveX deployment ready"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/thrivex.git
git push -u origin main
```

**Replace `YOUR_USERNAME` with your actual GitHub username!**

## Step 5: Verify on GitHub

1. Go to https://github.com/YOUR_USERNAME/thrivex
2. You should see all your files there ✅

## What This Does

✅ `git init` - Initializes Git repository  
✅ `git add .` - Adds all files  
✅ `git commit -m "..."` - Creates a commit (save point)  
✅ `git branch -M main` - Renames branch to 'main'  
✅ `git remote add origin ...` - Connects to GitHub  
✅ `git push` - Uploads to GitHub  

## After Push - Deploy to Server

Once on GitHub, you can deploy to:
- **Oracle Cloud** (Free forever 24/7)
- **PythonAnywhere**
- **Koyeb**
- **Railway**

See DEPLOYMENT.md for server deployment instructions.

## Troubleshooting

**Error: Git not found**
- Restart PowerShell after installing Git

**Error: Repository already exists**
- Delete `.git` folder and try again

**Error: Authentication failed**
- Use a Personal Access Token: https://github.com/settings/tokens
- Instead of password, use: `ghp_xxxxxxxxxxxx`


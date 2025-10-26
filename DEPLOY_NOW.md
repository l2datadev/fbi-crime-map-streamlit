# 🚀 Deploy Your FBI Crime Map App NOW

Everything is ready! Follow these steps to deploy your app to Streamlit Cloud.

---

## ✅ Current Status

Your new GitHub repository is ready at:
```
/Users/svb/Downloads/Crime_Data_FBI/fbi-crime-map-streamlit
```

**Files included:**
- ✅ crime_map_app.py (Main app)
- ✅ usa_county_crime_summary_2024.csv (Data)
- ✅ requirements.txt (Dependencies)
- ✅ .streamlit/config.toml (Settings)
- ✅ README.md (Documentation)
- ✅ LICENSE (MIT License)
- ✅ .gitignore (Git ignore rules)

**Git Status:**
- ✅ Repository initialized
- ✅ Initial commit created
- ⏳ Ready to push to GitHub

---

## 📋 Step-by-Step Instructions

### Step 1: Authenticate with GitHub (if not already logged in)

```bash
cd /Users/svb/Downloads/Crime_Data_FBI/fbi-crime-map-streamlit
gh auth login
```

Follow the prompts:
- Choose: GitHub.com
- Choose: HTTPS
- Authenticate: Yes
- Choose: Login with a web browser
- Copy the one-time code shown
- Press Enter to open browser
- Paste code and authorize

---

### Step 2: Create GitHub Repository

**Option A: Using GitHub CLI (Easiest)**

```bash
cd /Users/svb/Downloads/Crime_Data_FBI/fbi-crime-map-streamlit

# Create public repo and push
gh repo create fbi-crime-map-streamlit --public --source=. --remote=origin --push
```

That's it! The repo is created and code is pushed.

**Option B: Manual (Alternative)**

1. Go to https://github.com/new
2. Repository name: `fbi-crime-map-streamlit`
3. Description: "Interactive US County Crime Statistics Map - 2024 FBI Data"
4. Select: **Public**
5. Do NOT check "Initialize with README" (we already have one)
6. Click "Create repository"

Then push your code:
```bash
cd /Users/svb/Downloads/Crime_Data_FBI/fbi-crime-map-streamlit

# Link to GitHub (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/fbi-crime-map-streamlit.git

# Push code
git branch -M main
git push -u origin main
```

---

### Step 3: View Your GitHub Repository

```bash
# Open in browser
gh repo view --web
```

Or visit: `https://github.com/YOUR_USERNAME/fbi-crime-map-streamlit`

---

### Step 4: Deploy to Streamlit Cloud

#### 4a. Go to Streamlit Cloud

Visit: https://share.streamlit.io/

#### 4b. Sign in with GitHub

Click "Continue with GitHub" and authorize Streamlit

#### 4c. Create New App

1. Click "New app" button (top right)
2. Fill in the form:

```
Repository: YOUR_USERNAME/fbi-crime-map-streamlit
Branch: main
Main file path: crime_map_app.py
App URL (optional): fbi-crime-map or leave default
```

3. Click "Deploy!"

#### 4d. Wait for Deployment

- Takes 2-3 minutes
- You'll see a deployment log
- When complete, you'll see "Your app is live!"

---

### Step 5: Get Your App URL

Your app will be live at:

```
https://YOUR_USERNAME-fbi-crime-map-streamlit.streamlit.app
```

Or if you chose custom URL:

```
https://fbi-crime-map.streamlit.app
```

---

## ✅ Verify Deployment

Check that everything works:

1. ✅ App loads without errors
2. ✅ Map displays with counties
3. ✅ Dropdown menus work (crime types, states, colors)
4. ✅ Hover tooltips show county information
5. ✅ Summary statistics display correctly
6. ✅ Top 10 list shows data
7. ✅ Search function works
8. ✅ Data export button downloads CSV

---

## 🎉 Success! Now What?

### Update Your README

Add your live app URL to the README:

```bash
cd /Users/svb/Downloads/Crime_Data_FBI/fbi-crime-map-streamlit

# Edit README.md and replace placeholder with your actual URL
# Then commit and push
git add README.md
git commit -m "Update README with live app URL"
git push
```

### Share Your App

Copy your app URL and share it:

```
🗺️ Check out my FBI Crime Map visualization!
https://YOUR-USERNAME-fbi-crime-map-streamlit.streamlit.app

Interactive visualization of 2024 FBI crime data for all 3,235 US counties.
Features state filtering, 10 crime categories, and data export.

#DataVisualization #FBI #CrimeData #Streamlit #OpenData
```

Share on:
- Twitter/X
- LinkedIn
- Reddit (r/dataisbeautiful, r/datasets, r/streamlit)
- Hacker News
- Your portfolio/website

### Monitor Your App

1. **View Analytics:**
   - Go to https://share.streamlit.io/
   - Click on your app
   - Click "Analytics" to see visitors, usage, etc.

2. **Check Logs:**
   - Click "Manage app" → "Logs"
   - Monitor for any errors
   - See deployment status

3. **Reboot if Needed:**
   - Click "Manage app" → "Reboot app"
   - Useful if app crashes

---

## 🔄 Make Updates

To update your app:

```bash
cd /Users/svb/Downloads/Crime_Data_FBI/fbi-crime-map-streamlit

# Make changes to crime_map_app.py or other files
# Then:

git add .
git commit -m "Description of changes"
git push

# Streamlit Cloud auto-deploys in 1-2 minutes
```

---

## 🐛 Troubleshooting

### Issue: "Module not found" error

**Solution:** Update requirements.txt

```bash
echo "missing-package==1.0.0" >> requirements.txt
git add requirements.txt
git commit -m "Add missing dependency"
git push
```

### Issue: App won't load / crashes

**Check:**
1. View logs in Streamlit Cloud dashboard
2. Verify CSV file is in repo: `usa_county_crime_summary_2024.csv`
3. Check requirements.txt has all dependencies
4. Try rebooting app in dashboard

### Issue: GitHub authentication problems

```bash
# Re-authenticate
gh auth logout
gh auth login
```

### Issue: Can't push to GitHub

```bash
# Check remote
git remote -v

# If wrong, update it
git remote set-url origin https://github.com/YOUR_USERNAME/fbi-crime-map-streamlit.git
```

---

## 📞 Get Help

- **Streamlit Docs:** https://docs.streamlit.io/streamlit-community-cloud
- **Streamlit Forum:** https://discuss.streamlit.io/
- **GitHub CLI Help:** `gh help` or https://cli.github.com/manual/

---

## 🎯 Quick Commands Reference

```bash
# Navigate to repo
cd /Users/svb/Downloads/Crime_Data_FBI/fbi-crime-map-streamlit

# Create and push GitHub repo (all-in-one)
gh repo create fbi-crime-map-streamlit --public --source=. --remote=origin --push

# View repo in browser
gh repo view --web

# Make updates
git add .
git commit -m "Update description"
git push

# Check status
git status
git log --oneline

# Open Streamlit Cloud
open https://share.streamlit.io/
```

---

## ⏱️ Total Time

- **Step 1-2:** 2 minutes (GitHub setup)
- **Step 3-4:** 3 minutes (Streamlit Cloud setup)
- **Step 5:** 2-3 minutes (Deployment wait)

**Total: ~7-8 minutes from start to live app!**

---

**Ready? Let's do this! 🚀**

Start with:
```bash
cd /Users/svb/Downloads/Crime_Data_FBI/fbi-crime-map-streamlit
gh repo create fbi-crime-map-streamlit --public --source=. --remote=origin --push
```

# 🚀 Deploy Auto-Update Bot ke Render.com (GRATIS)

Complete step-by-step guide untuk deploy bot yang auto-update catalog!

---

## 📋 Yang Dibutuhkan:

1. ✅ GitHub account (gratis)
2. ✅ Render.com account (gratis)
3. ✅ 4 files (saya sudah buatkan)

---

## 🎯 Step-by-Step (15 menit):

### **STEP 1: Buat GitHub Account**

1. Buka: https://github.com
2. Klik **"Sign up"**
3. Daftar dengan email
4. Verify email
5. Done!

---

### **STEP 2: Buat Repository**

1. Login ke GitHub
2. Klik tombol **"+"** (kanan atas) → **"New repository"**
3. Settings:
   - **Repository name:** `moon-catalog-bot`
   - **Description:** "Auto-updating catalog bot for Moon Read"
   - **Public** (pilih ini)
   - ✅ Check "Add a README file"
4. Klik **"Create repository"**

---

### **STEP 3: Upload Files**

Di repository page:

1. Klik **"Add file"** → **"Upload files"**

2. Upload 5 files ini:
   - ✅ `moon_catalog_bot_AUTO.py`
   - ✅ `requirements.txt`
   - ✅ `render.yaml`
   - ✅ `.gitignore`
   - ✅ `titles_and_links_alphabetical.csv`

3. Scroll ke bawah
4. Klik **"Commit changes"**

**Repository sekarang ready!** ✅

---

### **STEP 4: Deploy ke Render**

#### **4.1 - Daftar Render**

1. Buka: https://render.com
2. Klik **"Get Started"**
3. Sign up dengan **GitHub** (paling mudah)
4. Authorize Render untuk access GitHub
5. Done!

#### **4.2 - Create New Service**

1. Di Render dashboard, klik **"New +"**
2. Pilih **"Background Worker"**
3. Klik **"Connect a repository"**
4. Pilih repository: **moon-catalog-bot**
5. Klik **"Connect"**

#### **4.3 - Configure Service**

Settings (most auto-detected from render.yaml):

- **Name:** `moon-catalog-bot` (otomatis)
- **Region:** Singapore atau yang terdekat
- **Branch:** main
- **Build Command:** `pip install -r requirements.txt` (otomatis)
- **Start Command:** `python moon_catalog_bot_AUTO.py` (otomatis)

**Plan:** Free (otomatis)

**Environment Variables:**
Tidak perlu, sudah di-set di code!

#### **4.4 - Deploy!**

1. Scroll ke bawah
2. Klik **"Create Background Worker"**
3. Wait... (1-3 menit)

**Bot will start deploying!** 🚀

---

### **STEP 5: First Run - Login Telegram**

**Ini bagian penting!** Bot perlu login ke Telegram pertama kali.

#### **5.1 - Check Logs**

1. Di Render dashboard
2. Klik service name: **moon-catalog-bot**
3. Klik tab **"Logs"**

You'll see logs scrolling...

#### **5.2 - Login Issue** ⚠️

**PROBLEM:** Render tidak bisa interactive input untuk login code!

**SOLUTION:** Kita perlu pre-login di local PC dulu!

---

## 🔧 Pre-Login Solution:

### **Method: Login di PC, Upload Session**

#### **1. Install di PC:**
```bash
pip install telethon
```

#### **2. Create login script:**

Buat file `login.py`:

```python
from telethon import TelegramClient

API_ID = 23598837
API_HASH = 'b0283b18614d8e4ce1707ece2bb3f9c3'

client = TelegramClient('catalog_monitor', API_ID, API_HASH)
client.start()
print("Login successful!")
client.disconnect()
```

#### **3. Run di PC:**
```bash
python login.py
```

- Masukkan phone: `+628979665650`
- Masukkan code dari Telegram
- Login success!

#### **4. File Created:**
Di folder yang sama, akan ada file:
- `catalog_monitor.session`

#### **5. Upload Session ke GitHub:**

1. Buka GitHub repository
2. Upload file `catalog_monitor.session`
3. Commit changes

#### **6. Redeploy Render:**

1. Buka Render dashboard
2. Klik service → Tab "Manual Deploy"
3. Klik **"Deploy latest commit"**

**Bot sekarang bisa login otomatis!** ✅

---

## ✅ Verification:

### **Check if Bot Running:**

#### **1. Check Logs:**
Di Render dashboard → Logs, you should see:
```
======================================================================
🤖 MOON READ AUTO-UPDATE CATALOG BOT
======================================================================
✅ Loaded 997 books
✅ Channel monitor active!
✅ Catalog bot active!
======================================================================
👀 Monitoring channel for new posts...
```

#### **2. Test Bot:**
1. Buka Telegram
2. Chat @MoonCatalogBot
3. Ketik `/start`
4. Bot should reply! ✅

#### **3. Test Auto-Update:**
1. Post novel baru di channel (dengan format 📖)
2. Check logs di Render
3. Should see: "🎉 NEW BOOK ADDED"
4. Test search di bot
5. New book should appear! ✅

---

## 🎉 SUCCESS!

Bot sekarang:
- ✅ Running 24/7 gratis di Render
- ✅ Auto-detect post baru
- ✅ Auto-update catalog
- ✅ User bisa search/browse

---

## 🔄 Maintenance:

### **Update Bot Code:**
1. Edit files di GitHub
2. Commit changes
3. Render auto-deploy! (atau manual deploy)

### **Check Logs:**
Render dashboard → Your service → Logs

### **Restart Bot:**
Render dashboard → Manual Deploy → "Clear build cache & deploy"

---

## ⚠️ Important Notes:

### **Render Free Tier:**
- ✅ 750 hours/month (cukup untuk 1 bot 24/7)
- ✅ Auto-restart kalau crash
- ⚠️ Sleep after 15 min inactivity (tapi bot Telegram tidak sleep karena terus receive updates)

### **Session File:**
- Session file penting untuk auto-login
- Jangan share session file!
- Kalau lost, login ulang di PC

### **GitHub Public Repo:**
- Code visible to public
- Token ada di code (OK untuk bot token)
- Session file di gitignore (secure)

---

## 💡 Tips:

### **Tip 1: Monitor Logs**
Check logs regularly untuk ensure bot detecting posts

### **Tip 2: Test Format**
Test dengan post dummy dulu untuk ensure format correct

### **Tip 3: Backup CSV**
Download CSV dari GitHub regularly untuk backup

### **Tip 4: Multiple Bots**
Render free tier cukup untuk 2-3 small bots

---

## 🆘 Troubleshooting:

### **"Deploy Failed"**
- Check requirements.txt
- Check Python version compatibility
- Check logs for specific error

### **"Bot Not Responding"**
- Check if service running (Render dashboard)
- Check logs for errors
- Restart service

### **"Login Error"**
- Re-upload session file
- Or login ulang di PC

### **"Post Not Detected"**
- Check post format (📖 emoji?)
- Check logs - bot might've detected but skipped
- Check channel ID correct

---

## 📊 Cost Comparison:

| Platform | Cost | Setup | Auto-Login |
|----------|------|-------|------------|
| **Render** | Free | Medium | Need workaround |
| **PythonAnywhere Paid** | $5/mo | Easy | Easy |
| **VPS** | $3-5/mo | Hard | Easy |
| **PC** | Free | Easy | Easy |

---

## 🎯 Final Checklist:

- [ ] GitHub account created
- [ ] Repository created
- [ ] Files uploaded
- [ ] Render account created
- [ ] Background Worker created
- [ ] Session file generated & uploaded
- [ ] Bot deployed
- [ ] Logs checked
- [ ] Bot tested on Telegram
- [ ] Auto-update tested

---

## ✨ Result:

**Bot running 24/7 gratis dengan auto-update catalog!** 🎉

Post novel baru → Bot detect → Catalog update → User bisa search!

**Fully automated!** 🤖✨

---

Mau mulai deploy sekarang? Saya bisa guide step-by-step! 😊

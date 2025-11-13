# 🔄 Auto-Update Catalog Bot - Setup Guide

Bot ini akan **OTOMATIS** mendeteksi post baru di channel dan update catalog!

---

## ✨ Fitur Auto-Update:

### **Cara Kerja:**
1. ✅ Anda post novel baru di channel moon_read
2. ✅ Bot otomatis detect post baru
3. ✅ Bot extract judul dari post (📖 emoji)
4. ✅ Bot tambahkan ke catalog CSV
5. ✅ Catalog langsung ter-update!

**Tidak perlu manual update lagi!** 🎉

---

## 📋 Yang Berubah:

### **Sebelum (Manual):**
```
1. Anda post novel → 
2. Extract data manual → 
3. Update CSV manual → 
4. Upload CSV ke server
```

### **Sesudah (Auto):**
```
1. Anda post novel → 
2. Bot auto-detect → 
3. Bot auto-update CSV! ✅
```

---

## 🚀 Setup (PythonAnywhere):

### **Step 1: Upload Files**
Upload 3 files ke PythonAnywhere:
1. `moon_catalog_bot_AUTO.py` (script baru)
2. `titles_and_links_alphabetical_FIXED.csv` (catalog existing)
3. Rename CSV jadi: `titles_and_links_alphabetical.csv`

### **Step 2: Install Libraries**
```bash
pip3 install python-telegram-bot --user
pip3 install telethon --user
```

### **Step 3: First Run (Login)**
```bash
python3 moon_catalog_bot_AUTO.py
```

**Pertama kali:** Bot akan minta login code Telegram (untuk monitor channel)
- Masukkan kode yang diterima di Telegram
- Login sekali saja, next time auto-login

### **Step 4: Bot Running!**
Bot sekarang:
- ✅ Monitor channel moon_read
- ✅ Detect post baru
- ✅ Auto-update catalog
- ✅ Ready untuk user search/browse

---

## 🎯 Format Post Yang Dideteksi:

Bot akan detect post dengan format:
```
📖 JUDUL NOVEL
🖋️ Author
...
```

**Penting:** Post harus ada emoji 📖 sebelum judul!

### **Contoh Post Yang Terdeteksi:**
```
📖 TEMPEST NIGHT
🖋️ Ridi
📌 Fantasy Romance
...
```

Bot akan extract: **TEMPEST NIGHT**

### **Post Yang Tidak Terdeteksi:**
```
Novel baru hari ini!
Tempest Night
...
```
(Tidak ada 📖 emoji)

---

## 💻 Commands Baru:

### **User Commands:**
- `/search keyword` - Search novel
- `/katalog` - Browse catalog
- `/random` - Random book
- `/stats` - Catalog statistics ⭐ NEW
- `/refresh` - Reload catalog ⭐ NEW

### **New Features:**
- 📊 `/stats` - Lihat total buku, breakdown per huruf
- 🔄 `/refresh` - Reload catalog kalau ada update manual

---

## 📊 Monitoring:

### **Logs Yang Akan Muncul:**

**Saat Post Baru Detected:**
```
🎉 NEW BOOK ADDED: Tempest Night
   Link: https://t.me/moon_read/1299
   Total books: 998
✅ Saved 998 books to catalog
```

**Saat Post Tanpa Judul:**
```
⏭️ Post without book title, skipping...
```

**Saat Duplicate:**
```
⏭️ Book already in catalog: Tempest Night
```

---

## 🔐 Security & Credentials:

Bot butuh 2 set credentials:

### **1. Telethon (Monitor Channel)**
- API_ID: `23598837` ✅ (sudah di-set)
- API_HASH: `b0283b18614d8e4ce1707ece2bb3f9c3` ✅ (sudah di-set)
- Phone: `+628979665650` (untuk login pertama kali)

### **2. Telegram Bot**
- BOT_TOKEN: `8278022191:...` ✅ (sudah di-set)

**Semua sudah configured!** Tinggal run!

---

## 📁 Files Yang Dibuat:

Bot akan create/update files:

1. **titles_and_links_alphabetical.csv**
   - Main catalog (sorted A-Z)
   - Auto-updated saat post baru

2. **catalog_backup.csv**
   - Backup sebelum update
   - Safety net kalau ada error

3. **catalog_monitor.session**
   - Telethon session file
   - Auto-created, jangan delete!

---

## 🧪 Testing:

### **Test 1: Post Novel Baru**
1. Post di channel dengan format:
   ```
   📖 TEST NOVEL AUTO UPDATE
   🖋️ Test Author
   ```
2. Cek logs bot - should see "NEW BOOK ADDED"
3. Test search: `/search test novel`
4. Should find the new book!

### **Test 2: Existing User**
1. User ketik: `/search tempest`
2. Bot reply dengan hasil
3. User ketik: `/stats`
4. Bot tampilkan statistics

---

## ⚠️ Important Notes:

### **Bot Harus Running:**
- Bot monitor channel **real-time**
- Kalau bot off, post baru tidak akan didetect
- Post yang missed saat bot off **TIDAK** akan di-add
- Solusi: Keep bot running 24/7 (PythonAnywhere paid atau VPS)

### **Format Post:**
- **HARUS** ada emoji 📖 sebelum judul
- Judul di antara 📖 dan 🖋️
- Kalau format berbeda, bot tidak detect

### **Duplicate Detection:**
- Bot check link, bukan judul
- Kalau link sama = skip
- Kalau post di-delete lalu re-post = add ulang

---

## 🔄 How It Works (Technical):

```
Channel Post → Telethon Event → Extract Title → 
Check Duplicate → Add to Memory → 
Sort Alphabetically → Save to CSV → Done!
```

**Real-time updates!** No manual work needed! ✨

---

## 💡 Tips:

### **Tip 1: Consistent Format**
Selalu pakai format yang sama:
```
📖 JUDUL
🖋️ Author
...
```

### **Tip 2: Monitor Logs**
Check logs regularly untuk ensure post ke-detect

### **Tip 3: Backup**
Bot auto-backup, tapi good practice:
- Download CSV manually 1x/week
- Keep local backup

### **Tip 4: Testing**
Test dengan post test dulu sebelum actual novel

---

## 🆘 Troubleshooting:

### **"Post tidak ke-detect"**
- Check format post (ada 📖?)
- Check bot masih running
- Check logs untuk error

### **"Judul salah extract"**
- Pastikan format konsisten
- 📖 langsung diikuti judul
- 🖋️ sebagai separator

### **"CSV tidak update"**
- Check write permission
- Check disk space
- Check logs untuk error

### **"Bot crash setelah beberapa jam"**
- PythonAnywhere free: Restart manual
- Atau upgrade ke paid ($5/bulan)
- Atau pakai VPS

---

## 🎉 Benefits:

✅ **No manual update** - Save hours of work!
✅ **Real-time catalog** - Always up-to-date
✅ **Automatic sorting** - Alphabetical order maintained
✅ **Error handling** - Backup & duplicate detection
✅ **User-ready** - Instant search new books

---

## 📞 Support:

Kalau ada issues:
1. Check logs di console
2. Check file permissions
3. Test dengan post sederhana
4. Restart bot

**Ready to go auto-pilot?** 🚀

Just upload files, run bot, and post novels!
Bot akan handle the rest! 🤖✨

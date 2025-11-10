# 🚀 How to Start UI Dashboard

## Method 1: Using Python Server (Recommended)

### Steps:

1. **Open PowerShell/Terminal**

2. **Navigate to UI folder:**
   ```powershell
   cd .\boat_rockerz_reviews\UI\
   ```

3. **Start the server:**
   ```powershell
   python start_server.py
   ```

4. **Access dashboards:**
   Browser will auto-open. If not, navigate to:
   - Phase 1: http://localhost:8000/UI/phase1.html
   - Phase 2: http://localhost:8000/UI/phase2.html
   - Phase 3: http://localhost:8000/UI/phase3.html
   - **Main Dashboard:** http://localhost:8000/index.html

5. **Stop server:**
   Press `Ctrl + C` in terminal

---

## Method 2: Using index.html (Direct Access)

### Steps:

1. **Navigate to project root:**
   ```powershell
   cd .\boat_rockerz_reviews\
   ```

2. **Open index.html in browser:**
   ```powershell
   start index.html
   ```
   
   **OR** double-click `index.html` file directly

3. **Navigate using the dashboard menu:**
   - Click "Phase 1", "Phase 2", or "Phase 3" buttons
   - View all results in one place

---

## Method 3: Windows Batch File (Quick Launch)

### Steps:

1. **Double-click** `START_DASHBOARDS.bat` in UI folder

2. Server starts automatically and opens browser

---

## Troubleshooting

### Port 8000 Already in Use

**Error:**
```
OSError: [WinError 10048] Only one usage of each socket address...
```

**Solution:**
```powershell
# Kill existing Python processes
Get-Process python | Stop-Process -Force

# Restart server
cd UI
python start_server.py
```

---

## URLs Quick Reference

| Dashboard | URL |
|-----------|-----|
| Main Dashboard | http://localhost:8000/index.html |
| Phase 1 | http://localhost:8000/UI/phase1.html |
| Phase 2 | http://localhost:8000/UI/phase2.html |
| Phase 3 | http://localhost:8000/UI/phase3.html |

---

**Last Updated:** November 10, 2025

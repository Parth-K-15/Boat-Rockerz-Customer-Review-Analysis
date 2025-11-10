# Instructions to View Phase 3 Dashboard

## The Server is Already Running! ✅

You don't need to start it again. Just open your browser and go to:

**http://localhost:8000/UI/phase3.html**

If the page is already open, just refresh it (press F5 or Ctrl+R).

---

## If You Need to Restart the Server:

### Step 1: Stop the Current Server
1. Look for the terminal window running the server
2. Click on that terminal window
3. Press `Ctrl + C` to stop the server

### Step 2: Start the Server Again
Run this command in PowerShell:
```powershell
cd "c:\Users\DELL\Desktop\New folder (5)\boat_rockerz_reviews\UI"
python start_server.py
```

---

## Dashboard URLs:
- Phase 1: http://localhost:8000/UI/phase1.html
- Phase 2: http://localhost:8000/UI/phase2.html
- Phase 3: http://localhost:8000/UI/phase3.html

---

## Troubleshooting:

**If you get "Port already in use" error:**
- The server is already running somewhere
- Find the terminal running it and close it
- Or use a different port by editing start_server.py (change PORT = 8000 to PORT = 8001)

**If you get 404 errors:**
- Make sure you're using the correct URL with /UI/ in the path
- Example: http://localhost:8000/UI/phase3.html (not http://localhost:8000/phase3.html)

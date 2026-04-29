# 📋 Project Navigation Guide

## 🗂️ Quick File Lookup

### 🚀 To Run the App

- **Desktop Shortcut**: Click "BuyList Helper" on Desktop ⭐ **EASIEST**
- **Command Line**: `python src/main.py`
- **Executable**: `.\dist\BuyList Helper.exe`

### 📖 To Understand the Code

1. **Start Here**: `README.md` - Overview and quick start
2. **Then Read**: `CODE_ORGANIZATION.md` - Detailed code guide
3. **Implementation**: `src/main.py` - Main application

### ✅ To Test Everything

```powershell
python test_project.py
```

Expected: 8/8 tests passing ✅

### 🔨 To Rebuild the Executable

```powershell
.\build_exe.ps1
```

Creates: `dist\BuyList Helper.exe`

### 🔧 To Create Desktop Shortcut

```powershell
.\launchers\create_shortcut_pythonw.ps1
```

Creates: Shortcut on Desktop

---

## 📁 File Directory with Purposes

```
BuyList_Helper/
│
├── 📄 README.md                     ← Start here for quick overview
├── 📄 CODE_ORGANIZATION.md          ← Detailed code structure guide
├── 📄 ORGANIZATION_SUMMARY.md       ← What was cleaned up
│
├── 🔧 build_exe.ps1                ← Script to rebuild .exe
├── 📦 BuyList_Helper.spec          ← PyInstaller configuration
├── 📦 requirements-build.txt        ← PyInstaller dependencies
│
├── 🧪 test_project.py              ← Run: python test_project.py
│
├── 📂 src/                          ← Application source code
│   ├── main.py                      ← MAIN APPLICATION (547 lines)
│   ├── shopify_api.py              ← Shopify API calls
│   └── api_config.py               ← API configuration
│
├── 🔐 config/                       ← Configuration files
│   ├── .env                         ← Your credentials (keep secret!)
│   └── requirements.txt             ← Python dependencies
│
├── 📊 data/                         ← Sample CSV files
│   ├── Example_BL.csv              ← Full buylist example
│   └── test_cards.csv              ← Test data
│
├── 🚀 launchers/                    ← Desktop shortcut creators
│   ├── create_shortcut_pythonw.ps1 ← PowerShell script
│   └── create_shortcut_pythonw.bat ← Batch script
│
├── 🎨 assets/                       ← Visual resources
│   └── GG.ico                       ← Application icon
│
├── 📦 dist/                         ← Distribution (auto-generated)
│   └── BuyList Helper.exe           ← The compiled executable
│
└── 🏗️ build/                         ← Build files (auto-generated)
```

---

## 🎯 Common Tasks & Where to Find Them

### "I want to change the highlight color"

→ File: `src/main.py`, Line ~280  
→ Look for: `highlight_yellow`, change `#ffff99`

### "I want to change the highlighting threshold (currently 5)"

→ File: `src/main.py`, Line ~260  
→ Look for: `if total_qty > 5:`, change 5 to your number

### "I want to add a new button"

→ File: `src/main.py`, Line ~130  
→ Look for: `top_frame = tk.Frame(self.root)`, add button creation

### "I want to change window size"

→ File: `src/main.py`, Line ~42  
→ Look for: `self.root.geometry("800x600")`, change dimensions

### "I want to add a new CSV column"

→ File: `src/main.py`, Line ~225  
→ Look for: `quantity_index = headers.index("Quantity")`  
→ Add similar line for your new column

### "I need to rebuild the .exe"

→ Run: `.\build_exe.ps1`

### "I want to see test results"

→ Run: `python test_project.py`

---

## 🔍 Understanding the Code Flow

### When You Click "Select CSV File"

```
1. upload_file()
2. Opens file dialog
3. Reads CSV file
4. Stores in self.current_data
5. Calls display_table()
```

### When You Click "Check Shopify Inventory"

```
1. check_shopify_inventory()
2. Extracts card names from CSV
3. Queries Shopify API
4. Shows progress bar
5. Updates self.shopify_inventory dict
6. Calls display_table() to refresh with highlighting
7. Shows results messagebox
```

### When Table Displays Data

```
1. display_table() is called
2. Clears old data
3. Sets up column headers
4. For each row:
   - Get CSV quantity
   - Get Shopify quantity
   - Check: csv_qty + shopify_qty > 5?
   - If yes: Apply yellow highlight
   - Add row to table
5. Table shows with scrollbars
```

---

## 📊 Code Statistics

| Component       | Lines      | Status                  |
| --------------- | ---------- | ----------------------- |
| main.py         | 547        | ✅ Clean, organized     |
| shopify_api.py  | ~200       | ✅ Working              |
| api_config.py   | ~50        | ✅ Configured           |
| test_project.py | 350        | ✅ 8/8 passing          |
| **Total**       | **~1,147** | **✅ Production Ready** |

---

## ✅ Quality Checklist

Before making changes, verify:

- [ ] Read: `CODE_ORGANIZATION.md`
- [ ] Tests pass: `python test_project.py`
- [ ] App runs: `python src/main.py`

After making changes, verify:

- [ ] Tests still pass: `python test_project.py`
- [ ] App still works: `python src/main.py`
- [ ] Rebuild .exe: `.\build_exe.ps1`

---

## 🎓 Learning Resources in This Project

1. **GUI Development** → `src/main.py` uses tkinter
2. **API Integration** → `src/shopify_api.py` uses GraphQL
3. **File Handling** → `src/main.py` has CSV parsing
4. **Testing** → `test_project.py` shows 8 types of tests
5. **PyInstaller** → `BuyList_Helper.spec` and `build_exe.ps1`

---

## 🚨 Common Issues & Solutions

| Issue                    | Solution                                                 |
| ------------------------ | -------------------------------------------------------- |
| "Module not found"       | Check `config/.env` has credentials                      |
| "Can't import tkinter"   | Python usually includes it, reinstall if needed          |
| "Scrollbars not showing" | Resize window (don't maximize)                           |
| "Tests fail"             | Run `python test_project.py` to see details              |
| ".exe won't run"         | Delete `dist/` folder and rebuild with `.\build_exe.ps1` |

---

## 📞 Need Help?

### Check the Files In This Order

1. `README.md` - Overview
2. `CODE_ORGANIZATION.md` - Code structure
3. `src/main.py` - Actual implementation (well-commented)
4. `test_project.py` - How things should work

### Debug by Running

```powershell
python src/main.py
```

Console will show detailed error messages.

---

**Last Updated**: April 29, 2026  
**Project Status**: ✅ Production Ready  
**Test Results**: ✅ 8/8 Passing  
**Clutter Level**: 🟢 Clean & Organized

---

# 🎊 Your project is now clean, organized, and easy to navigate!

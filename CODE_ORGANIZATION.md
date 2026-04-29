# Code Organization Guide

## Project Overview

BuyList Helper is organized for clarity and maintainability. This guide explains the codebase structure.

---

## 📂 Directory Structure

```
BuyList_Helper/
│
├── src/                              # Application source code
│   ├── main.py                       # Main GUI application (547 lines)
│   ├── shopify_api.py               # Shopify API integration
│   └── api_config.py                # API configuration
│
├── config/                          # Configuration files
│   ├── .env                         # Credentials (not in git)
│   └── requirements.txt             # Python dependencies
│
├── data/                            # Sample data for testing
│   ├── Example_BL.csv               # Full buylist example
│   └── test_cards.csv               # Test dataset
│
├── launchers/                       # Desktop shortcut creators
│   ├── create_shortcut_pythonw.ps1 # PowerShell script
│   └── create_shortcut_pythonw.bat # Batch script
│
├── assets/                          # Application resources
│   └── GG.ico                       # Window icon
│
├── build/                           # Build artifacts (auto-generated)
├── dist/                            # Distribution folder (auto-generated)
│
├── test_project.py                  # Comprehensive test suite
├── build_exe.ps1                    # Build executable script
├── BuyList_Helper.spec              # PyInstaller configuration
├── requirements-build.txt           # Build dependencies
├── README.md                        # Quick start guide
└── CODE_ORGANIZATION.md             # This file
```

---

## 🔍 Source Code: `src/main.py` (547 lines)

Main application organized in logical sections:

### Section 1: Initialization & Setup (Lines 35-160)

**Purpose:** Initialize the application and UI structure

**Key Methods:**

- `__init__(root)` - Constructor, sets up window and initial state
- `center_window()` - Center window on screen at startup
- `setup_styles()` - Configure Treeview colors and fonts
- `create_widgets()` - Build all GUI buttons and table

**Important Variables:**

- `self.current_file` - Path to loaded CSV
- `self.current_data` - Loaded CSV data in memory
- `self.shopify_inventory` - Dict of card name → Shopify quantity
- `self.tree` - Treeview widget (the data table)

### Section 2: File Handling (Lines 162-220)

**Purpose:** Load and parse CSV files

**Key Methods:**

- `upload_file()` - Open file dialog and load CSV
- Returns after displaying table via `display_table()`

**Expected CSV Columns:**

```
Card, Game, Set, Quantity, Store Credit Buy Price (each)
```

### Section 3: Data Display & Rendering (Lines 220-375)

**Purpose:** Render data in table with highlighting

**Key Methods:**

- `display_table(rows)` - Core rendering method
  - Clears table
  - Sets up column headers
  - Adds data rows with tags
  - Applies highlighting logic
- `add_formatted_column_data(rows)` - Add "Card [Set]" column
- `add_formatted_column()` - UI button handler

**Highlighting Logic:**

```python
# YELLOW: When CSV Quantity + Shopify Quantity > 5
if shopify_qty >= 0:
    total_qty = csv_qty + shopify_qty
    if total_qty > 5:
        tags = ["highlight_yellow"]
```

**Table Layout:**

- Vertical scrollbar on right (auto-hidden if not needed)
- Horizontal scrollbar on bottom (for wide data)
- Grid-based layout ensures scrollbars stay visible

### Section 4: Shopify API Integration (Lines 378-528)

**Purpose:** Query Shopify inventory and update display

**Key Methods:**

- `check_shopify_inventory()` - Main Shopify check method
  - Extracts all card names from CSV
  - Queries Shopify API
  - Updates `self.shopify_inventory` dict
  - Refreshes table with highlighting
  - Shows progress bar during check
  - Displays summary in messagebox

**Progress Tracking:**

- Creates `Toplevel` window for progress
- Shows card name being checked
- Displays progress bar (current/total)
- Auto-closes when done

**Error Handling:**

- Checks if CSV is loaded first
- Catches API errors gracefully
- Shows user-friendly error messages

---

## 🔌 Shopify API: `src/shopify_api.py`

Handles all Shopify GraphQL API calls.

**Key Methods:**

- `__init__()` - Load credentials from environment
- `test_connection()` - Verify API access works
- `search_inventory(card_name)` - Search for card
- Returns: `{"name": "...", "quantity": 0}`

**Error Handling:**

- Graceful fallback if API fails
- Returns 0 quantity on error (treated as "not searched")

---

## ⚙️ Configuration: `src/api_config.py`

API tier and rate limiting settings.

**Current Settings:**

- **ACTIVE_TIER**: "starter"
- **Rate Limits**:
  - 50 requests/minute
  - 100 cards/request
  - 1000 requests/day

---

## 🧪 Testing: `test_project.py` (350 lines)

8 comprehensive tests validating the application:

1. **Module Imports** - Verify imports work
2. **Folder Structure** - Check required folders exist
3. **Required Files** - Verify all files present
4. **Environment Config** - Check .env has credentials
5. **Dependencies** - Check Python packages installed
6. **CSV Format** - Validate CSV structure
7. **API Setup** - Check Shopify API works
8. **Desktop Shortcut** - Verify shortcut exists

**Run Tests:**

```powershell
python test_project.py
```

**Expected:** All 8 tests pass ✅

---

## 📝 How to Add a New Feature

### Example: Add a "Clear Table" Button

1. **Add button to UI** (main.py, line ~130):

```python
clear_button = tk.Button(
    top_frame,
    text="Clear Table",
    command=self.clear_table,
    font=("Arial", 11)
)
clear_button.pack(side=tk.LEFT, padx=5)
```

2. **Implement method** (main.py, before Shopify section):

```python
def clear_table(self):
    """Clear the data table"""
    for item in self.tree.get_children():
        self.tree.delete(item)
    self.current_data = []
    messagebox.showinfo("Cleared", "Table cleared")
```

3. **Test it**:

```powershell
python src/main.py
```

4. **Update tests** if needed:

```powershell
python test_project.py
```

5. **Rebuild .exe**:

```powershell
.\build_exe.ps1
```

---

## 🔄 Development Workflow

1. **Make changes** to Python files
2. **Test locally**: `python src/main.py`
3. **Run test suite**: `python test_project.py`
4. **Fix any issues** until all tests pass
5. **Rebuild .exe**: `.\build_exe.ps1`
6. **Create desktop shortcut**: `.\launchers\create_shortcut_pythonw.ps1`

---

## 📊 Code Metrics

| File            | Lines | Purpose                 |
| --------------- | ----- | ----------------------- |
| main.py         | 547   | GUI and business logic  |
| shopify_api.py  | ~200  | Shopify API integration |
| api_config.py   | ~50   | Configuration           |
| test_project.py | 350   | Test suite              |

**Total Source Code:** ~800 lines (manageable and clean!)

---

## 🛠️ Common Tasks

### Change Highlighting Threshold

File: `src/main.py`, Line ~260

```python
if total_qty > 5:  # Change 5 to your threshold
    tags = ["highlight_yellow"]
```

### Change Highlight Color

File: `src/main.py`, Line ~280

```python
self.tree.tag_configure(
    "highlight_yellow",
    background="#ffff99",  # Change hex color
    foreground="black"
)
```

### Change Window Default Size

File: `src/main.py`, Line ~42

```python
self.root.geometry("800x600")  # Width x Height
```

### Modify CSV Columns

File: `src/main.py`, Line ~225

```python
quantity_index = headers.index("Quantity")  # Column name
card_index = headers.index("Card")  # Column name
```

---

## 📞 Debugging Tips

### Enable Error Output

Run in terminal instead of .exe:

```powershell
python src/main.py
```

### Check Environment Variables

```powershell
cat config/.env
```

### Verify Shopify Connection

```powershell
python -c "from src.shopify_api import ShopifyAPI; api = ShopifyAPI(); print(api.test_connection())"
```

### Count Lines of Code

```powershell
(Get-Content src/main.py | Measure-Object -Line).Lines
```

---

## ✅ Quality Checklist

Before committing changes:

- [ ] All 8 tests pass: `python test_project.py`
- [ ] Code runs without errors: `python src/main.py`
- [ ] No import errors: `python -c "from src.main import CSVUploaderApp"`
- [ ] .exe rebuilds: `.\build_exe.ps1`
- [ ] Desktop shortcut works
- [ ] Comments added for complex logic
- [ ] No unused imports

---

## 📚 Key Concepts

### Highlighting System

- Highlighting is applied via Treeview `tags`
- Tags are configured with colors
- Applied based on `csv_qty + shopify_qty > 5`

### Shopify Integration

- GraphQL API (not REST)
- Credentials from environment
- Results cached in `self.shopify_inventory`
- Returns -1 if not searched, 0+ for actual quantity

### Table Layout

- Uses `grid()` not `pack()` for predictable layout
- Scrollbars in dedicated grid cells
- Ensures scrollbars visible even when resizing

---

**Last Updated:** April 29, 2026  
**Version:** 1.0  
**Status:** Production Ready ✅

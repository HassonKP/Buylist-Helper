# BuyList Helper# BuyList Helper# BuyList Helper

A desktop application for managing trading card buylist inventory with Shopify integration.A tkinter-based desktop application for managing trading card buylist inventory with Shopify integration.A tkinter-based desktop application for managing trading card buylist inventory with Shopify integration.

---## 🚀 Quick Start (3 Ways to Run)## 📁 Project Structure

## ⚡ QUICK ANSWER: "Will it work without Python?"### Option 1: Desktop Shortcut (⭐ EASIEST - Single Click)```

### ✅ YES - If you use the Executable (.exe)BuyList_Helper/

| Installation Method | Python Required? | Works on Any PC? |**Already set up on this computer:**├── src/ # Source code

|---------------------|-----------------|-----------------|

| **Use .exe file** | ❌ NO | ✅ YES |- Double-click **"BuyList Helper"** on your Desktop│ ├── main.py # Main GUI application

| Use full folder + Python | ✅ YES | ❌ NO |

| Use full folder + Python + VS Code | ✅ YES | ✅ YES |- App launches immediately│ ├── shopify_api.py # Shopify GraphQL API

**BEST OPTION:** Share just the `.exe` file - works on any Windows PC!│ └── api_config.py # API configuration

---**To create on another computer:**├── config/ # Configuration

## 🚀 Quick Start (Choose One)1. Copy entire `BuyList_Helper` folder to desired location│ ├── .env # Credentials

### ✅ Option 1: Easiest - Just Run the Executable2. Open PowerShell and navigate to the folder:│ └── requirements.txt # Dependencies

**For computers that DON'T have Python:** ````powershell├── data/ # Sample data

`````powershell cd path\to\BuyList_Helper├── launchers/                    # Desktop shortcut scripts

.\BuyList Helper.exe

```   ```├── assets/                       # Application icon



**That's it!** No Python, no VS Code, just double-click and run.   ````



File size: ~15 MB  3. Run the shortcut creator:├── build_exe.ps1 # Build script

Setup time: 0 minutes

Requirements: None   ```powershell├── test_project.py               # Test suite



---   .\launchers\create_shortcut_pythonw.ps1└── README.md                     # This file



### ✅ Option 2: Desktop Shortcut (Easiest after first run)   ```



**First time setup (if on the same computer):**4. A shortcut named "BuyList Helper" will appear on your Desktop



```powershell5. Done! Double-click it to run## 🚀 Quick Start

.\launchers\create_shortcut_pythonw.ps1

```### Option 2: Run from Python (For Developers)### Run the App



Then: Double-click "BuyList Helper" on Desktop every time**Requirements:** Python 3.10+ installed**Option 1: Desktop Shortcut (Easiest)**



**For other computers:**```powershell- Double-click "BuyList Helper" on your Desktop



1. Copy the `.exe` filecd path\to\BuyList_Helper

2. On their computer, run: `.\launchers\create_shortcut_pythonw.ps1`

3. They'll have a desktop shortcutpython src/main.py**Option 2: Python**



---```



### ⚙️ Option 3: Run from Python (For Developers)```powershell



**Requires:** Python 3.10+ installed### Option 3: Run the Executable (No Python Needed)python src/main.py



```powershell```

python src/main.py

```**Requirements:** Nothing extra needed



---**Option 3: Executable**



## 💾 Sharing the App with Others````powershell



### Scenario 1: Their Computer Has NO Python.\dist\BuyList Helper.exe```powershell



**Use this method:**```.\dist\BuyList Helper.exe



1. On YOUR computer, create the executable:````

   ```powershell

   .\build_exe.ps1---

`````

## 📋 Features

2. Copy the file: `dist\BuyList Helper.exe` (~15 MB)

## 💾 Installation on Another System

3. Share via:
   - Email- **CSV Upload** - Load trading card buylist

   - USB drive

   - Cloud storage (OneDrive, Google Drive, etc.)### Method 1: Copy Executable Only (⭐ SIMPLEST - 15 MB)- **Shopify Integration** - Query inventory in Shopify

4. **They just double-click the .exe - Done!**- **Smart Highlighting** - Yellow rows when CSV + Shopify > 5

### Scenario 2: Their Computer Has Python Installed**On your current system:**- **Scrollbars** - Vertical and horizontal scrolling

**You can use either method:**1. Build the executable:- **Progress Tracking** - Real-time API feedback

- **Method A:** Share just the `.exe` (easiest for them) ```powershell

- **Method B:** Share entire folder

  .\build_exe.ps1## 📊 CSV Format

**If sharing full folder:**

````

1. Copy entire `BuyList_Helper` folder

2. The file `dist\BuyList Helper.exe` is now ready to shareRequired columns:

2. On their computer, open PowerShell in the folder

**On another system:**```csv

3. Run:

```powershell1. Copy the `.exe` file to any locationCard,Game,Set,Quantity

pip install -r config/requirements.txt

```2. Double-click to runCharizard,Pokemon,Base Set,2



4. Configure credentials in `config/.env`3. Done! (No installation needed)```



5. Run:### Method 2: Copy Full Project (Better for Development)## 🔧 Configuration

```powershell

python src/main.py**On your current system:**Edit `config/.env`:

````

1. Copy entire `BuyList_Helper` folder

### Scenario 3: They're a Developer (Need to modify code)

````````

1. Share entire `BuyList_Helper` folder

**On another system:**SHOPIFY_STORE_DOMAIN=your-store.myshopify.com

2. They install:

   - Python 3.10+ (from python.org)1. Paste the folderSHOPIFY_ADMIN_API_ACCESS_TOKEN=your_token_here

   - VS Code (optional, from code.visualstudio.com)

   - Dependencies: `pip install -r config/requirements.txt`2. Open PowerShell in the folder```



3. They edit `src/main.py` or other files3. Install Python dependencies:



4. They rebuild: `.\build_exe.ps1`   ```powershell## ✅ Testing



---   pip install -r config/requirements.txt



## 📋 Installation Methods Comparison   ``````powershell



### Method A: Just the .exe (⭐ RECOMMENDED)4. Configure credentials:python test_project.py



| Aspect | Details |   - Edit `config/.env` with your Shopify details```

|--------|---------|

| **What to send** | `dist\BuyList Helper.exe` |5. Create desktop shortcut:

| **File size** | ~15 MB |

| **Installation time** | 1 second (just copy) |   ```powershellAll 8 tests should pass ✅

| **Python needed?** | ❌ NO |

| **VS Code needed?** | ❌ NO |   .\launchers\create_shortcut_pythonw.ps1

| **What to do** | Double-click .exe |

| **Can edit code?** | ❌ NO |   ```## 🔄 Build .exe



### Method B: Full Folder + Python6. Done! Use desktop shortcut to launch



| Aspect | Details |```powershell

|--------|---------|

| **What to send** | Entire `BuyList_Helper` folder |### Method 3: Email/Cloud Deployment.\build_exe.ps1

| **Folder size** | ~100 MB |

| **Installation time** | 5-10 minutes |```````

| **Python needed?** | ✅ YES (must install) |

| **VS Code needed?** | ❌ NO |**Package for distribution:**

| **What to do** | Install Python, run setup, run app |

| **Can edit code?** | ✅ YES |1. Rebuild executable: `.\build_exe.ps1`## 📦 Dependencies



### Method C: Full Folder + Python + VS Code2. Create folder with:

   - `BuyList Helper.exe` (from dist folder)- tkinter (built-in)

| Aspect | Details |

|--------|---------|   - `README.md` (setup instructions)- requests

| **What to send** | Entire `BuyList_Helper` folder |

| **Folder size** | ~100 MB |3. Email or upload to cloud storage- python-dotenv

| **Installation time** | 15-20 minutes |

| **Python needed?** | ✅ YES (must install) |4. Recipients download and double-click `.exe` to run

| **VS Code needed?** | ✅ YES (must install) |

| **What to do** | Install both, run setup, develop |Install:

| **Can edit code?** | ✅ YES |

---

---

```powershell

## 🎯 My Recommendation

## 📋 First Time Setuppip install -r config/requirements.txt

**For most users:** Use **Method A (Just .exe)**

```

**Steps:**

### Step 1: Install Python (If Method 2 Selected)

1. On your computer:

   ```powershell## 🐛 Troubleshooting

   .\build_exe.ps1

   ```- Download from https://www.python.org/



2. Find the file: `dist\BuyList Helper.exe`- Check "Add Python to PATH" during installation| Issue | Solution |



3. Send it to them (email, USB, cloud storage)- Verify: `python --version` in PowerShell| ---------------------- | ------------------------------- |



4. They double-click it - **App runs immediately!**| App won't start | Check `config/.env` credentials |



No Python. No VS Code. No setup. Just works.### Step 2: Install Dependencies| Scrollbars not visible | Resize window (don't maximize) |



---| Shopify check fails | Verify API token and internet |



## ✅ Features (All Methods)```powershell



- CSV file loadingpip install -r config/requirements.txt## 📞 Status

- Shopify inventory checking

- Smart highlighting (yellow = combined qty > 5)```

- Scrollbars for large datasets

- Real-time progress tracking- ✅ **8/8 tests passing**

- User-friendly error messages

Or manually:- ✅ **Production ready**

---

````powershell- ✅ **Last updated**: April 29, 2026

## 📊 CSV Format

pip install requests python-dotenv

Required columns:

```2. Load `data/Example_BL.csv` to test

```csv

Card,Game,Set,Quantity

Charizard,Pokemon,Base Set,2

Blastoise,Pokemon,Base Set,1### Step 3: Configure Credentials3. Click "Check JustTCG Prices"5. **Run**:

```



---

Edit `config/.env`:4. Click "Check Shopify Inventory" ```powershell

## 🔧 Configuration (If Using Python Methods)

````

Edit `config/.env`:

SHOPIFY_STORE_DOMAIN=your-store.myshopify.com5. Watch the progress bar for each python main.py

```

SHOPIFY_STORE_DOMAIN=your-store.myshopify.comSHOPIFY_ADMIN_API_ACCESS_TOKEN=your_access_token_here

SHOPIFY_ADMIN_API_ACCESS_TOKEN=your_token_here

````````

---

## ✅ Verification (All Methods)Get your Shopify token from:---

After setup, verify everything works:1. Shopify Admin → Settings → Apps & Integrations

````````powershell2. Develop apps → Create an app## Usage

python test_project.py

```3. Configuration → Admin API scopes (add "read_products", "read_inventory")



Expected: `8/8 tests passed ✅`4. Install app → Copy access token to `.env`## Testing



---



## 🐛 Troubleshooting### Step 4: Create Desktop Shortcut### Basic Workflow



### ".exe won't run"

- Try right-click → "Run as Administrator"

- Make sure it's actually an .exe file (not .py)```powershell### Run All Tests

- Try rebuilding: `.\build_exe.ps1`

.\launchers\create_shortcut_pythonw.ps1

### "App crashes on launch"

- Check `config/.env` has Shopify credentials```````bash1. **Upload CSV**: Click "Upload CSV File" and select your buylist

- Try the Python method: `python src/main.py` (shows error details)



### "Where do I get the credentials?"

- Shopify Admin → Settings → Apps & Integrations### Step 5: Test Everythingpython test_project.py2. **Check Prices**: Click "Check Prices" to fetch current prices from JustTCG

- Develop apps → Create an app

- Admin API → Install app → Copy token



### "I don't have Python - what do I do?"```powershell```3. **Review Results**: View cards with significant price changes (>5% in 24h)

- ✅ Use the `.exe` file - no Python needed!

- Or install Python from https://www.python.org/python test_project.py



### "I need to edit the code"```Expected: 8/8 tests pass ✅

- Use Method B or C (Python required)

- Install Python and VS Code

- Edit `src/main.py`

Expected output: `RESULT: 8/8 tests passed ✅`### CSV Format

---



## 📁 Project Structure

---### Test Highlighting Logic

````````

BuyList_Helper/

├── dist/ # ⭐ Your .exe is here

│ └── BuyList Helper.exe # Share this file!## 📋 Features```bashYour CSV must have these columns (in any order):

├── src/ # Source code

│ ├── main.py # Main application

│ ├── shopify_api.py # Shopify API

│ └── api_config.py # Config- **CSV Upload** - Load trading card buylist filespython test_highlighting.py

├── config/

│ ├── .env # Credentials- **Shopify Integration** - Query current inventory

│ └── requirements.txt # Python packages

├── launchers/ # Shortcut creators- **Smart Highlighting** - Yellow rows when CSV + Shopify > 5 units`````

├── data/ # Sample data

├── test_project.py # Tests- **Scrollbars** - Vertical & horizontal scrolling

└── build_exe.ps1 # Build script

`````- **Progress Tracking** - Real-time API feedbackCard, Game, Set, Printing, Condition, Quantity, Store Credit Price, Sell Price



---- **Error Handling** - User-friendly messages



## 📚 Additional Documentation---```



- **CODE_ORGANIZATION.md** - Code structure (for developers)---

- **NAVIGATION_GUIDE.md** - File locations

- **ORGANIZATION_SUMMARY.md** - Project details## Project StructureExample:



---## 📊 CSV Format



## ✅ Status````



- **Tests:** 8/8 passing ✅Your file must have these columns:

- **Platform:** Windows only

- **Python:** Not required for .exe method ✅BuyList_Helper/Card,Game,Set,Printing,Condition,Quantity,Store Credit Price,Sell Price

- **Last Updated:** April 29, 2026

```csv

---

Card,Game,Set,Quantity├── src/                      # Application codeCharizard,Pokemon,Base Set,Holo,Near Mint,1,500.00,750.00

## 🎯 Bottom Line

Charizard,Pokemon,Base Set,2

**Your question: "Will it work without Python?"**

Blastoise,Pokemon,Base Set,1│   ├── main.py              # Main GUIBlastoise,Pokemon,Base Set,Holo,Lightly Played,2,300.00,450.00

**Answer: YES! ✅**

`````

Just use the `.exe` file. It works on any Windows PC without Python, VS Code, or anything else installed.

│ ├── shopify_api.py # Shopify integration```

Send them: `dist\BuyList Helper.exe`

They do: Double-click **Required columns:** Card, Quantity

Result: App runs ✅

**Optional columns:** Game, Set, or any others│ ├── justtcg_api.py # JustTCG integration

---

**Ready to distribute!** 🚀

---│ └── api_config.py # API settings## API Tier Selection

## 🔧 Configuration├── config/ # Configuration

### Shopify Credentials│ ├── .env # API credentials (keep secret!)### Changing API Tier

Edit `config/.env`:│ └── requirements.txt # Python dependencies

````

SHOPIFY_STORE_DOMAIN=mystore.myshopify.com├── data/                   # Sample dataEdit `api_config.py` and change:

SHOPIFY_ADMIN_API_ACCESS_TOKEN=shpat_xxxxxxxxxxxxxxxxxxxxxxxx

```│   ├── Example_BL.csv     # 188 test cards



### Application Settings│   └── test_cards.csv     # 4 test cards```python



Edit `src/api_config.py` to change:├── docs/                  # DocumentationACTIVE_TIER = "free"  # Change to "starter" or "professional"

- Rate limits

- Request timeouts├── launchers/             # Desktop shortcuts & batch files```

- API tier

└── assets/               # Icons & images

---

```### Available Tiers

## ✅ Testing



Run full test suite:

```powershell---**Free** (Default)

python test_project.py

````

**Expected:** 8/8 tests pass ✅## Configuration- 100 requests/day

Tests verify:- 20 cards per request

- Module imports

- Project structure### Environment Variables (.env)- Best for: Testing, small buylists

- Required files

- Environment setup

- Dependencies installed

- CSV format```**Starter** (Recommended)

- API connectivity

- Desktop shortcutJUSTTCG_API_KEY=your_key_here

---SHOPIFY_STORE_DOMAIN=your-store.myshopify.com- 1,000 requests/day

## 🔄 Building ExecutableSHOPIFY_ADMIN_API_ACCESS_TOKEN=your_token_here- 100 cards per request

To rebuild the `.exe` file:```- 50 requests/minute

`````powershell- Best for: Active buylist monitoring

.\build_exe.ps1

```### Python Dependencies



**Requirements:** PyInstaller installed**Professional**

- Auto-installs if missing

- Generates `dist\BuyList Helper.exe````

- Takes 2-3 minutes

requests- 10,000 requests/day

---

python-dotenv- 500 cards per request

## 📦 Dependencies

```- 100 requests/minute

| Package | Purpose |

|---------|---------|- Best for: Enterprise-scale operations

| tkinter | GUI framework (built-in with Python) |

| requests | HTTP requests for API |Both auto-install if missing!

| python-dotenv | Environment variables |

## Features

Install all:

```powershell---

pip install -r config/requirements.txt

```- ✅ CSV upload and parsing



---## Key Features- ✅ Real-time price checking



## 🐛 Troubleshooting- ✅ >5% price change detection (24h window)



### "App won't start"✅ **CSV Upload & Display** - See all your buylist data- ✅ Smart rate limiting (respects API quotas)

- ✅ Check Python installed: `python --version`

- ✅ Check credentials in `config/.env`✅ **JustTCG API** - Check market prices (5 cards/batch, 100/day free)- ✅ User-friendly progress feedback

- ✅ Run: `python src/main.py` to see error details

✅ **Shopify Integration** - Real-time inventory lookup- ✅ Automatic delay management

### "Module not found"

- ✅ Install dependencies: `pip install -r config/requirements.txt`✅ **Progress Tracking** - Live updates while checking inventory- ✅ Daily request tracking

- ✅ Check you're in the project folder

✅ **Smart Highlighting** - Identifies issues automatically

### "Scrollbars not visible"

- ✅ Resize window (don't maximize it)✅ **Desktop Integration** - Custom launcher with icon## Rate Limiting

- ✅ Scrollbars appear when content exceeds visible area



### "Shopify check fails"

- ✅ Verify internet connection---The application automatically:

- ✅ Check Shopify token in `config/.env`

- ✅ Verify store domain is correct



### ".exe won't run"## Important Files- Tracks API requests throughout the day

- ✅ Delete `dist/` folder

- ✅ Rebuild with `.\build_exe.ps1`- Calculates optimal delays between requests

- ✅ Or run Python version: `python src/main.py`

| File | Purpose |- Warns user when daily quota is approaching

---

|------|---------|- Limits card checks to available quota

## 📁 Project Structure

| PROJECT_STATUS.md | Current project status |

`````

BuyList_Helper/| STRUCTURE.md | Detailed folder organization |No configuration needed - works automatically based on selected tier.

├── src/ # Source code

│ ├── main.py # Main application (547 lines)| TESTING_GUIDE.md | How to test everything |

│ ├── shopify_api.py # Shopify API integration

│ └── api_config.py # Configuration| docs/SHOPIFY_API_IMPROVEMENTS.md | API technical details |## Troubleshooting

├── config/ # Settings

│ ├── .env # Credentials| docs/README.md | Full documentation |

│ └── requirements.txt # Dependencies

├── data/ # Sample data### "API Key not found"

│ ├── Example_BL.csv # Full example

│ └── test_cards.csv # Test data---

├── launchers/ # Desktop shortcuts

├── assets/ # Icons- Create `.env` file with `JUSTTCG_API_KEY=your_key`

├── dist/ # Compiled executable

├── test_project.py # Test suite## Troubleshooting- Ensure `.env` is in the project root directory

├── build_exe.ps1 # Build script

└── README.md # This file

````

### App won't start### "Rate limited: Can only check X of Y cards"

---

```bash

## 📚 Documentation

python test_project.py- You've reached your daily API quota

- **README.md** (this file) - Quick start & installation ⭐ **START HERE**

- **CODE_ORGANIZATION.md** - Code structure & methods```- Try again tomorrow or upgrade to a higher tier

- **NAVIGATION_GUIDE.md** - Finding files & common tasks

- **ORGANIZATION_SUMMARY.md** - Project cleanup detailsCheck the error output



---### "No data loaded"



## ✅ Status### Shopify check hangs



- **Tests:** 8/8 passing ✅- It's not hanging, just slow (rate limited at 2 req/sec)- Ensure CSV has required columns: Card, Game, Set, Printing, Condition

- **Status:** Production ready ✅

- **Last Updated:** April 29, 2026- Watch the progress bar- Check that file is properly formatted



---- Takes 2-5 minutes for 188 cards



## 🎯 Next Steps### Slow price checking



1. **Run the app:**### Wrong highlighting

   - Double-click desktop shortcut, OR

   - Run `python src/main.py`- Run: `python test_highlighting.py`- This is normal - app respects rate limits to avoid API throttling



2. **Load a CSV file:**- Verify your CSV format matches Example_BL.csv- Upgrade to Starter tier for faster checking (50 req/min)

   - Click "Select CSV File"

   - Choose your buylist



3. **Check Shopify:**---## File Structure

   - Click "Check Shopify Inventory"

   - Wait for progress bar



4. **Review results:**## Documentation```

   - Yellow highlighting shows combined inventory > 5

BuyList_Helper/

---

- **PROJECT_STATUS.md** - Overall status & features├── main.py                 # Main GUI application

## 💡 Tips

- **STRUCTURE.md** - How the project is organized├── justtcg_api.py          # JustTCG API wrapper

- 📖 Read **CODE_ORGANIZATION.md** to understand the code

- 🔍 Use **NAVIGATION_GUIDE.md** to find any file- **TESTING_GUIDE.md** - Step-by-step testing├── api_config.py           # Configuration & tier settings

- ✅ Run **test_project.py** to verify setup

- 🏗️ Use **build_exe.ps1** to rebuild after changes- **docs/SHOPIFY_API_IMPROVEMENTS.md** - Technical details├── .env                    # API key (not in repo)



---- **docs/README.md** - Complete reference├── test_cards.csv          # Sample data for testing



**Ready to use! 🎉**└── README.md               # This file


---```



## Support## Documentation



1. Check TESTING_GUIDE.md- `EXECUTIVE_SUMMARY.md` - Business case and upgrade path

2. Run `python test_project.py` to validate setup- `JUSTTCG_API.md` - API integration details

3. Check docs/README.md for detailed help- `CSV_FORMAT_REPORT.md` - CSV format specification

4. Review PROJECT_STATUS.md for current issues- `RATE_LIMITING_SOLUTION.md` - Rate limiting explanation



---## Support



**Version 2.0** | Last Updated: March 12, 2026For API documentation: https://justtcg.com/api

For bug reports or feature requests: Contact your development team


````

#### Option 3: Create a Desktop Shortcut (Windows)

1. Right-click on the desktop
2. Select "New" → "Shortcut"
3. Enter the path: `c:\Users\killi\Desktop\BuyList_Helper\run_app.bat`
4. Name it "CSV File Uploader"
5. Right-click the shortcut, select "Properties"
6. Click "Change Icon..." to customize the icon

## How to Use

1. Launch the app by double-clicking the icon/shortcut or running it from terminal
2. Click the "Select CSV File" button
3. Choose a CSV file from your computer
4. The app will display the file information (rows and columns)
5. You'll see a success message if the upload is valid

## Troubleshooting

### Python not found

- Install Python from https://www.python.org/
- Make sure to check "Add Python to PATH" during installation

### tkinter not found

- On Windows: Usually included with Python
- On Mac: `brew install python-tk`
- On Linux: `sudo apt-get install python3-tk`

## Future Enhancements

- Display CSV data in a table
- Export processed data
- Drag-and-drop file upload
- Data filtering and sorting
- More file format support

```

```

```

```

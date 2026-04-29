# Desktop Launcher - BuyList Helper

## Quick Start

A desktop shortcut has been created for you! You can now launch the app directly from your desktop without using Visual Studio Code.

**Desktop Icon:** Uses the custom GG.ico logo for a professional look!

### What Was Created

1. **`BuyList Helper.lnk`** (Desktop Shortcut with GG Icon)
   - Located on your Desktop
   - Shows the GG logo icon
   - Double-click to launch the app
   - **NO console window** - launches silently!

2. **`run_silent.vbs`** (Silent Launcher - Windows Standard)
   - Launches the app without showing a black console window
   - This is the recommended way to run Python apps on Windows
   - Called automatically by the shortcut

3. **`run_buylist_helper.bat`** (Batch Launcher - Alternative)
   - Alternative launcher (shows console window)
   - Useful for debugging if needed
   - Can be run manually from the folder

4. **`GG.ico`** (Custom Icon)
   - Professional GG logo
   - Used for the desktop shortcut
   - Branding for your app

## How to Use

### Method 1: Desktop Shortcut (Recommended)

```
1. Look on your Desktop for "BuyList Helper"
2. Double-click the icon
3. App launches immediately!
```

### Method 2: From the Folder

```
1. Navigate to: c:\Users\killi\Desktop\BuyList_Helper
2. Double-click: run_buylist_helper.bat
3. App launches!
```

### Method 3: Command Line (Any Folder)

```
cd c:\Users\killi\Desktop\BuyList_Helper
python main.py
```

## Silent Launch (No Console Window)

### How It Works

When you double-click the desktop shortcut, the app launches **silently** without showing a black console window. This is achieved using a VBScript wrapper (`run_silent.vbs`) which is the Windows standard way to launch GUI applications.

- ✅ Desktop shortcut: Launches silently (no window)
- ✅ Professional appearance: Just the GUI, no console
- ✅ Standard Windows approach: Used by many professional apps

### Why This is Better

| Method           | Console Window | Use Case                    |
| ---------------- | -------------- | --------------------------- |
| Desktop Shortcut | ❌ No          | Normal use (silent & clean) |
| Batch File       | ✅ Yes         | Debugging / troubleshooting |
| Command Line     | ✅ Yes         | Development / testing       |

### If You Need to See Errors

If the app isn't working and you want to see error messages:

1. Navigate to: `c:\Users\killi\Desktop\BuyList_Helper`
2. Double-click: `run_buylist_helper.bat`
3. You'll see any error messages in the console

## Sharing the App

If you want to share this with others:

1. **Copy the entire folder** to their computer
2. **Share the desktop shortcut** - they can place it on their Desktop too
3. Or have them run: `python main.py` from the folder

## Troubleshooting

**Issue: "Python not found" when launching**

- Solution: Make sure Python is installed and in your PATH
- Test: Open Command Prompt and type `python --version`

**Issue: Shortcut says "Python is not recognized"**

- Solution: Edit `run_buylist_helper.bat` to use full path to Python
- Example: `C:\Users\killi\AppData\Local\Programs\Python\Python312\python.exe main.py`

**Issue: App window closes immediately**

- The batch file has `pause` to keep the window open if there's an error
- Check the error message that appears

## Files Involved

- **`BuyList Helper.lnk`** - Desktop shortcut (created on Desktop)
- **`run_buylist_helper.bat`** - Batch file launcher
- **`create_desktop_shortcut.ps1`** - Script that created the shortcut
- **`main.py`** - The actual application

## Next Steps

1. **Check your Desktop** - You should see "BuyList Helper" icon
2. **Double-click it** to launch the app
3. **Upload your buylist CSV** and start using it!

---

**Status**: Ready to use! ✅

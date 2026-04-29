# BuyList Helper

A Python desktop application for monitoring trading card buylist prices using the JustTCG API.

## Installation

### Requirements

- Python 3.6+
- tkinter (usually included with Python)
- Internet connection

### Setup

1. **Clone/Download** the project
2. **Install dependencies**:

   ```powershell
   pip install requests python-dotenv
   ```

3. **Get API Key**:
   - Sign up at [JustTCG](https://justtcg.com)
   - Get your API key from dashboard

4. **Configure**:
   - Create `.env` file in project root:
     ```
     JUSTTCG_API_KEY=your_api_key_here
     ```

5. **Run**:
   ```powershell
   python main.py
   ```

## Usage

### Basic Workflow

1. **Upload CSV**: Click "Upload CSV File" and select your buylist
2. **Check Prices**: Click "Check Prices" to fetch current prices from JustTCG
3. **Review Results**: View cards with significant price changes (>5% in 24h)

### CSV Format

Your CSV must have these columns (in any order):

```
Card, Game, Set, Printing, Condition, Quantity, Store Credit Price, Sell Price
```

Example:

```
Card,Game,Set,Printing,Condition,Quantity,Store Credit Price,Sell Price
Charizard,Pokemon,Base Set,Holo,Near Mint,1,500.00,750.00
Blastoise,Pokemon,Base Set,Holo,Lightly Played,2,300.00,450.00
```

## API Tier Selection

### Changing API Tier

Edit `api_config.py` and change:

```python
ACTIVE_TIER = "free"  # Change to "starter" or "professional"
```

### Available Tiers

**Free** (Default)

- 100 requests/day
- 20 cards per request
- Best for: Testing, small buylists

**Starter** (Recommended)

- 1,000 requests/day
- 100 cards per request
- 50 requests/minute
- Best for: Active buylist monitoring

**Professional**

- 10,000 requests/day
- 500 cards per request
- 100 requests/minute
- Best for: Enterprise-scale operations

## Features

- ✅ CSV upload and parsing
- ✅ Real-time price checking
- ✅ >5% price change detection (24h window)
- ✅ Smart rate limiting (respects API quotas)
- ✅ User-friendly progress feedback
- ✅ Automatic delay management
- ✅ Daily request tracking

## Rate Limiting

The application automatically:

- Tracks API requests throughout the day
- Calculates optimal delays between requests
- Warns user when daily quota is approaching
- Limits card checks to available quota

No configuration needed - works automatically based on selected tier.

## Troubleshooting

### "API Key not found"

- Create `.env` file with `JUSTTCG_API_KEY=your_key`
- Ensure `.env` is in the project root directory

### "Rate limited: Can only check X of Y cards"

- You've reached your daily API quota
- Try again tomorrow or upgrade to a higher tier

### "No data loaded"

- Ensure CSV has required columns: Card, Game, Set, Printing, Condition
- Check that file is properly formatted

### Slow price checking

- This is normal - app respects rate limits to avoid API throttling
- Upgrade to Starter tier for faster checking (50 req/min)

## File Structure

```
BuyList_Helper/
├── main.py                 # Main GUI application
├── justtcg_api.py          # JustTCG API wrapper
├── api_config.py           # Configuration & tier settings
├── .env                    # API key (not in repo)
├── test_cards.csv          # Sample data for testing
└── README.md               # This file
```

## Documentation

- `EXECUTIVE_SUMMARY.md` - Business case and upgrade path
- `JUSTTCG_API.md` - API integration details
- `CSV_FORMAT_REPORT.md` - CSV format specification
- `RATE_LIMITING_SOLUTION.md` - Rate limiting explanation

## Support

For API documentation: https://justtcg.com/api  
For bug reports or feature requests: Contact your development team

```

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

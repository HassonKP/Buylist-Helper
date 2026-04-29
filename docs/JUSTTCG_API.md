# JustTCG API Integration

## Overview

The app integrates with the JustTCG API to check for price changes in trading card games including:

- Magic: The Gathering
- One Piece Card Game
- Star Wars Unlimited

## How It Works

1. **Load CSV** - Upload your buylist CSV file with these columns:
   - Column A: **Card** - Card name
   - Column B: **Game** - Game type (MTG, One Piece, Star Wars, etc.)
   - Column C: **Set** - Set name
   - Column D: **Printing** - Foil / Normal
   - Column E: **Condition** - Near Mint / Lightly Played / Moderately Played / Heavily Played
   - Column F: **Quantity** - Quantity owned

2. **Click "Check Price Changes (5%)"** - The app will:
   - Extract all card information from your CSV
   - Search for cards using the card name + set name query
   - Filter results by condition and printing type
   - Calculate the 24-hour price change
   - Display any cards with >5% price change in 24 hours

## CSV Requirements

Your CSV must have these columns in this order:

| Column | Name      | Example                                   |
| ------ | --------- | ----------------------------------------- |
| A      | Card      | Baby 5                                    |
| B      | Game      | MTG                                       |
| C      | Set       | The Azure Sea's Seven Release Event Cards |
| D      | Printing  | Normal                                    |
| E      | Condition | Near Mint                                 |
| F      | Quantity  | 4                                         |

## Supported Games

The app recognizes the following game formats:

| Game                 | Aliases                                 |
| -------------------- | --------------------------------------- |
| Magic: The Gathering | MTG, Magic, magic-the-gathering         |
| One Piece Card Game  | One Piece, OP, one-piece-card-game      |
| Star Wars Unlimited  | Star Wars, SW, SWU, star-wars-unlimited |
| Yu-Gi-Oh!            | YuGiOh, Yu-Gi-Oh, YGO                   |
| Pokémon              | Pokemon, Pokémon                        |

## API Format

The app uses the JustTCG **Search Query** method to find cards:

```
GET https://api.justtcg.com/v1/cards?q={search_query}&condition={condition}&printing={printing}&limit=5
  -H "X-API-Key: your_api_key_here"
```

**Parameters:**

- **q** (required): Search query combining card name and set name (e.g., `Black Lotus Alpha`)
- **condition** (optional): Abbreviated condition code (NM, LP, MP, HP, DMG, S)
- **printing** (optional): Title-case printing type (Normal, Foil)
- **limit**: 5 (returns top matching results)

**Condition Abbreviations:**

| Full Name         | API Code |
| ----------------- | -------- |
| Near Mint         | NM       |
| Lightly Played    | LP       |
| Moderately Played | MP       |
| Heavily Played    | HP       |
| Damaged           | DMG      |
| Sealed            | S        |

**Examples:**

Magic: The Gathering

```
GET https://api.justtcg.com/v1/cards?q=Black%20Lotus%20Alpha&condition=NM&printing=Normal&limit=5
  -H "X-API-Key: your_api_key_here"
```

One Piece Card Game

```
GET https://api.justtcg.com/v1/cards?q=Baby%205%20The%20Azures%20Seas%20Seven&condition=NM&printing=Normal&limit=5
  -H "X-API-Key: your_api_key_here"
```

Yu-Gi-Oh!

```
GET https://api.justtcg.com/v1/cards?q=Lich%20Lord%20Force%20of%20the%20Breaker&condition=NM&printing=Normal&limit=5
  -H "X-API-Key: your_api_key_here"
```

## Features

- **Multi-Game Support** - Recognizes MTG, One Piece, Star Wars, Yu-Gi-Oh!, and Pokémon
- **CSV-Based Configuration** - Game, Condition, and Printing come directly from your CSV
- **5% Threshold Testing** - Default set to 5% for testing
- **Automatic Format Normalization** - Converts various input formats to JustTCG format
- **24-Hour Price Change** - Shows recent price movement (`priceChange24hr` field)
- **Progress Dialog** - Shows progress while checking prices
- **Result Display** - Shows card name, set, condition, printing, and price change
- **Condition Filtering** - Filters by condition (NM, LP, MP, HP, DMG, S)
- **Printing Filtering** - Filters by printing type (Normal, Foil)

## API Configuration

Store your JustTCG API key in `.env`:

```

JUSTTCG_API_KEY=your_key_here

```

## Customization Options

To change the threshold, modify in `main.py`:

```python
price_changes = api.check_bulk_cards(
    card_info_list,
    threshold=5.0  # Change this value (e.g., 10.0 for 10%)
)
```

To change the condition or printing type, modify the `check_prices()` method or update `justtcg_api.py`.

## Notes

- API calls may take a few seconds depending on the number of cards
- The app queries the API in sequence to avoid rate limiting
- Cards not found in the API will be skipped
- Price changes are only shown if they exceed the threshold

## Next Steps

- Adjust the 5% threshold based on testing results
- Add ability to customize threshold in the UI
- Add export of price change results
- Save results for tracking over time

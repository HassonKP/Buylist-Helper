# Shopify API Search - Issues Found & Solutions

## Critical Findings from Validator

Your Shopify inventory validator has identified **5 cards with missing inventory**:

### Cards Missing Inventory (Current vs Total)

| Card                                              | Current API (First Only) | Should Find (All Variants) | Missing     |
| ------------------------------------------------- | ------------------------ | -------------------------- | ----------- |
| **Aerith Gainsborough**                           | 2                        | 3                          | **1 unit**  |
| **Blasphemous Edict**                             | 1                        | 3                          | **2 units** |
| **Cecil, Dark Knight // Cecil, Redeemed Paladin** | 2                        | 3                          | **1 unit**  |
| **Clarion Conqueror**                             | 2                        | 3                          | **1 unit**  |
| **Crystal Barricade**                             | 1                        | 2                          | **1 unit**  |

---

## The Problem

### Current API Behavior (Strategy 1: First Variant Only)

```python
# Current code in shopify_api.py
query = 'title:Aerith Gainsborough'
# Returns: First product match only
# Result: 2 copies (Foil)
# Missing: 1 copy (Normal/Borderless)
```

### What It Should Do (Strategy 2: All Variants)

```python
# Proposed code
query = 'title:Aerith Gainsborough'
# Returns: ALL matching variants
# Result: 3 copies (2 Foil + 1 Normal)
# Missing: 0 ✓
```

---

## Aerith Gainsborough Example

**Your Shopify has:**

1. Aerith Gainsborough [FINAL FANTASY] (Foil, NM) → **2 in stock**
2. Aerith Gainsborough (Borderless) [FINAL FANTASY] (Normal, NM) → **1 in stock**

**Your buylist has:**

- Aerith Gainsborough, quantity 4

**Current behavior:**

- API searches for "Aerith Gainsborough"
- Returns ONLY first variant (Foil)
- Finds: 2 copies
- Buylist: 4 + Shopify: 2 = 6 → RED ✅ (correct by accident)

**Actual inventory:**

- Aerith exists in 3 total variants on Shopify
- If matching by variant type could get up to 3 copies
- But currently missing the Borderless variant

---

## Why This Happens

### In Your Shopify CSV Export

```
Title                                           Printing  Qty
Aerith Gainsborough [FINAL FANTASY]            Foil      2
Aerith Gainsborough (Borderless) [FINAL FANTASY] Normal   1
```

Both are separate products in Shopify:

- Different titles (one has "Borderless" marker)
- Different printing types (Foil vs Normal)
- Both have the SAME base card name

### GraphQL Search Limitations

When we search for `title:Aerith Gainsborough`:

```
Matches found:
  1. "Aerith Gainsborough [FINAL FANTASY]" ← Returns this (first)
  2. "Aerith Gainsborough (Borderless) [...]" ← Missing this
```

We only take the first result!

---

## Solution

### Update shopify_api.py

Change `search_product_by_title()` to get ALL variants:

**Before:**

```python
def search_product_by_title(self, title: str) -> Optional[Dict]:
    # Returns first product only
    results = ...get products...
    if products:
        return products[0]["node"]  # Only first!
    return None
```

**After:**

```python
def search_all_product_variants(self, title: str):
    # Returns ALL matching products
    # Aggregates inventory across variants
    results = ...get products...
    if products:
        return products  # All matches!
    return None
```

### Implementation Steps

1. **Modify GraphQL query** to return more results
   - Change `first: 1` to `first: 10` (get up to 10 variants)

2. **Aggregate variants**
   - Loop through all matching products
   - Sum inventory across all variants
   - Return total quantity

3. **Optional: Add printing/condition matching**
   - If buylist specifies "Foil", match only Foil variants
   - If buylist says "Normal", match only Normal variants
   - Or sum ALL variants if no specification

---

## Code Changes Needed

### In src/shopify_api.py

#### Change 1: Update the search query

```python
# Old: first: 1
# New: first: 10 (get more results)

query = """
query SearchProducts($query: String!) {
  products(first: 10, query: $query) {  # Changed from first: 1
    edges {
      node {
        id
        title
        variants(first: 10) { ... }
      }
    }
  }
}
"""
```

#### Change 2: Aggregate results

```python
def get_total_inventory(self, card_name: str) -> int:
    """
    Get TOTAL inventory for a card across ALL variants
    """
    query = """..."""  # Search for card

    data = self._call_graphql(query, variables)
    products = data.get("products", {}).get("edges", [])

    total_qty = 0
    for product_edge in products:
        product = product_edge.get("node", {})
        # Sum inventory from this product
        variants = product.get("variants", {}).get("edges", [])
        for variant_edge in variants:
            variant = variant_edge.get("node", {})
            # Add variant inventory...
            total_qty += inventory_for_this_variant

    return total_qty  # Return total, not first only
```

---

## Impact Analysis

### Cards Affected

- **5 cards** currently returning incomplete data
- **40 cards** working correctly

### Expected After Fix

- **Aerith Gainsborough**: 2 → 3 (+1)
- **Blasphemous Edict**: 1 → 3 (+2)
- **Cecil**: 2 → 3 (+1)
- **Clarion Conqueror**: 2 → 3 (+1)
- **Crystal Barricade**: 1 → 2 (+1)

### Potential Highlighting Changes

If any of these were used in your buylist:

- Totals will go UP by 1-2 units
- Could cause more RED highlights
- But more ACCURATE

---

## Next Steps

1. **Decide on matching strategy:**
   - Option A: Sum ALL variants (current plan)
   - Option B: Match exact printing type only
   - Option C: Let user choose

2. **Implement in shopify_api.py:**
   - Update query to get `first: 10` instead of `first: 1`
   - Change aggregation to sum ALL variants

3. **Test against your CSV:**
   - Run validator again
   - Verify no more [WARNING] messages
   - Confirm totals match CSV

4. **Update main.py:**
   - Highlight may change for Aerith + 3 cards
   - Verify highlighting still correct

---

## Recommendation

**IMPLEMENT OPTION A: Sum All Variants**

Reasons:

- Simplest implementation
- Most accurate inventory
- Users probably want to know TOTAL stock
- If they specify "Foil", can handle separately later

Would you like me to implement this fix now?

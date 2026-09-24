# Buylist Review Rules

Use this document as the source of truth for employee buylist decisions.

## How To Write Rules

- Give each rule a unique ID (R1, R2, etc.).
- Keep each rule testable and specific.
- If a rule has exceptions, list them explicitly.
- If a rule has a threshold, include the exact number.

## Decision Flow

1. Hard rejects
2. Risk checks
3. Pricing checks
4. Inventory exposure checks
5. Final approve/reject logic

## Rules

### R1 - Quantity
- Type: Warning
- Description: If 5-8 of a card exists already we dont want more copies.
- Condition(s): The Card Name and Set Name match the card on the Buylist.
- Action if matched: If we have 5-8 of this card in the same set we dont want it.
- Exception(s): Unless it is a card that sells frequently or is apart of certain sets. Such as Base Set Unlimited.

### R2 - Card Reprints
- Type: warning
- Description: Cards are often reprinted in different sets. This means we need to take into account that this cards inventory count is in part divided across multiple sets.
- Condition(s): The total amount across all sets we probably want is: X = # of sets card is in. Y = 5 (The amount of a single card we want); X * Y. 
- Action if matched: Allow us to purchase cards for play.
- Exception(s): We always want atleast a few exact cards, for instance: Card X exists in 4 sets. We have 20 copies of card X, but 0 in Set 1, even though taking 1 more of Card X puts us past 20 copies across all sets that is ok.

### R3 - Card Condition
- Type: hard_reject | warning 
- Description: Each card has a condition NM, LP, MP, HP, or DMG. This can be treated as a subcategory of the card.
- Condition(s): Card X total desired is 8, and we have 3 DMG, 5 HP. We have 8 of card X.
- Action if matched: We dont want to buy anymore DMG or HP of this card.
- Exception(s): We do want to buy the card if it is MP or Better.

### R4 - Expensive Cards
- Type: Warning | Check | Investigate
- Description: Cards over value Y need more attention and stricter rules. 
- Condition(s): If Y is 100, and Card X is 100 dollars it is now a Expensive or HVC (High Value Card).
- Action if matched: We need to know how many of this card do we actually want? It will sit around 1-5 copies, often closer to 1. We will need to know when the last time we sold this card was if ever. We will need to check the price change of this card over the last week, 2 weeks and month. 
- Exception: There is no exception, we need to really make sure to examine cards that are expensive/HVC.

## Machine-Ready Rule Schema (Draft v1)

Use this schema for app logic so every row can produce a deterministic result.

### Normalized Enums

- severity: hard_reject | manual_review | warn | pass
- scope: card_set_condition | card_set | card_global | condition_global | price_band
- comparator: gt | gte | lt | lte | eq | neq | between
- decision: reject | review | accept | accept_with_note

### Required Runtime Fields

- card_name
- set_name
- game
- condition
- csv_quantity
- shopify_quantity_same_set_same_condition
- shopify_quantity_same_set_all_conditions
- shopify_quantity_all_sets_same_condition
- shopify_quantity_all_sets_all_conditions
- offered_buy_cash
- offered_buy_credit
- current_sell_price
- days_since_last_sale
- units_sold_30d
- units_sold_90d
- price_change_7d_pct
- price_change_14d_pct
- price_change_30d_pct

### Rule Object Template

```yaml
id: R1
name: Max Copies Per Set
enabled: true
severity: warn
scope: card_set
priority: 100
when:
	lhs: shopify_quantity_same_set_all_conditions
	op: gte
	rhs: 5
then:
	decision: review
	message: "Already holding at or above preferred set-level quantity."
exceptions:
	- type: high_velocity
		condition: units_sold_30d >= 3
		decision: accept_with_note
```

## Deterministic Rules (Proposed)

These preserve your intent while making outputs machine-actionable.

### R1 - Quantity Per Set
- id: R1
- severity: warn
- scope: card_set
- primary condition: shopify_quantity_same_set_all_conditions >= 5
- decision: review
- message: Already at preferred inventory level for this card and set.
- exception A: if 5 <= qty <= 8 and units_sold_30d >= FAST_SELL_THRESHOLD then accept_with_note
- exception B: if set_name in ALWAYS_STOCK_SETS then accept_with_note
- pending values: FAST_SELL_THRESHOLD, ALWAYS_STOCK_SETS

### R2 - Reprint Balancing Across Sets
- id: R2
- severity: warn
- scope: card_global
- derived values:
	- desired_total_for_card = active_set_count_for_card * target_per_set
- primary condition: shopify_quantity_all_sets_all_conditions >= desired_total_for_card
- decision: review
- message: Aggregate inventory across printings/sets is at target.
- required exception: if shopify_quantity_same_set_all_conditions < minimum_per_set then accept_with_note
- pending values: target_per_set (suggest 5), minimum_per_set (suggest 1)

### R3 - Condition Gate
- id: R3
- severity: hard_reject
- scope: condition_global
- condition ranking: NM > LP > MP > HP > DMG
- primary condition:
	- if incoming_condition in [HP, DMG]
	- and shopify_quantity_all_sets_all_conditions >= desired_total_all_conditions
- decision: reject
- message: Do not add low-condition copies when total inventory target is already met.
- exception: if incoming_condition in [NM, LP, MP] then continue to next rules
- pending values: desired_total_all_conditions (suggest 8)

### R4 - High Value Card (HVC) Workflow
- id: R4
- severity: manual_review
- scope: price_band
- primary condition: current_sell_price >= HVC_PRICE_THRESHOLD
- decision: review
- required review checks:
	- target_hvc_copies range
	- days_since_last_sale
	- price_change_7d_pct
	- price_change_14d_pct
	- price_change_30d_pct
- default guardrails:
	- if days_since_last_sale > HVC_STALE_DAYS then reject
	- if shopify_quantity_all_sets_all_conditions >= HVC_MAX_COPIES then reject
	- if price_change_30d_pct <= HVC_MAX_DRAWDOWN_PCT then review
- pending values:
	- HVC_PRICE_THRESHOLD (suggest 100)
	- HVC_STALE_DAYS (suggest 90)
	- HVC_MAX_COPIES (suggest 2)
	- HVC_MAX_DRAWDOWN_PCT (suggest -15)

## Implementation Notes For App

- Evaluate rules in priority order and stop immediately on hard_reject.
- Return structured output per row:
	- final_decision
	- matched_rules
	- reason_codes
	- reviewer_required (true/false)
- Keep all threshold constants in one editable config file so policy updates do not require code changes.

## Inputs Required Per Buylist Row

- Card name
- Set
- Game
- Condition
- Quantity
- Offered buy price (cash)
- Offered buy price (credit)
- Current sell price
- Inventory on hand
- Velocity/liquidity metric
- Notes


## Change Log

- 2026-07-19: Initial rules drafted.
- 2026-07-19: Added Machine-Ready Rule Schema (Draft v1) and deterministic R1-R4 mapping with pending threshold values.

"""
API Configuration Settings

This file contains all configurable parameters for the JustTCG API integration.
Update these values when upgrading to different API tiers.
"""

# API Tier Configuration
# Current: Free Tier
# Upgrade options: Starter Plan, Professional Plan, etc.

API_CONFIG = {
    "free": {
        "name": "Free Tier",
        "daily_requests": 100,
        "monthly_requests": None,  # Unlimited (daily is limiting factor)
        "cards_per_request": 20,
        "requests_per_minute": None,  # No rate limit per minute
        "description": "Free tier - 100 requests/day, 20 cards/request"
    },
    "starter": {
        "name": "Starter Plan",
        "daily_requests": 1000,
        "monthly_requests": 10000,
        "cards_per_request": 100,
        "requests_per_minute": 50,
        "description": "Starter - 50 req/min, 100 cards/req, 1K req/day"
    },
    "professional": {
        "name": "Professional Plan",
        "daily_requests": 10000,
        "monthly_requests": 100000,
        "cards_per_request": 500,
        "requests_per_minute": 100,
        "description": "Professional - 100 req/min, 500 cards/req"
    }
}

# SELECT YOUR CURRENT TIER HERE
ACTIVE_TIER = "starter"  # Change to "free", "professional", etc.

# Get active configuration
ACTIVE_CONFIG = API_CONFIG[ACTIVE_TIER]

# Display current tier info
if __name__ == "__main__":
    print(f"\n{'='*70}")
    print(f"JustTCG API Configuration")
    print(f"{'='*70}")
    print(f"Active Tier: {ACTIVE_CONFIG['name']}")
    print(f"Description: {ACTIVE_CONFIG['description']}")
    print(f"\nLimits:")
    print(f"  Daily Requests: {ACTIVE_CONFIG['daily_requests']}")
    if ACTIVE_CONFIG['monthly_requests']:
        print(f"  Monthly Requests: {ACTIVE_CONFIG['monthly_requests']}")
    print(f"  Cards per Request: {ACTIVE_CONFIG['cards_per_request']}")
    if ACTIVE_CONFIG['requests_per_minute']:
        print(f"  Requests per Minute: {ACTIVE_CONFIG['requests_per_minute']}")
    print(f"{'='*70}\n")

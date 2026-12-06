+++
title = "GetActiveChapterUpgradeMarketProductListings"
api_version = "101051"
category = "General"
+++

# GetActiveChapterUpgradeMarketProductListings

Retrieves a list of market product IDs for active chapter upgrades.

## Signature

```lua
GetActiveChapterUpgradeMarketProductListings(*[MarketDisplayGroup|#MarketDisplayGroup]* _displayGroup_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| displayGroup | MarketDisplayGroup | The market display group to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The market product ID for a chapter upgrade listing. |

## Example

```lua
local marketProductIds = { GetActiveChapterUpgradeMarketProductListings(MARKET_DISPLAY_GROUP_CHAPTER_UPGRADE) }

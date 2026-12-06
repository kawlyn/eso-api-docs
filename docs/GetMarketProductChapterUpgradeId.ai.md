+++
title = "GetMarketProductChapterUpgradeId"
api_version = "101051"
category = "General"
+++

# GetMarketProductChapterUpgradeId

Retrieves the chapter upgrade ID associated with a specific market product ID.

## Signature

```lua
GetMarketProductChapterUpgradeId(*integer* _marketProductId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The ID of the market product to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| chapterUpgradeId | integer | The ID of the chapter upgrade associated with the market product. |

## Example

```lua
local marketProductIds = { GetActiveChapterUpgradeMarketProductListings(MARKET_DISPLAY_GROUP_CHAPTER_UPGRADE) }

for _, marketProductId in ipairs(marketProductIds) do
    local chapterUpgradeId = GetMarketProductChapterUpgradeId(marketProductId)
end

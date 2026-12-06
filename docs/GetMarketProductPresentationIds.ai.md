+++
title = "GetMarketProductPresentationIds"
api_version = "101051"
category = "General"
+++

# GetMarketProductPresentationIds

Retrieves the presentation ID and product ID for a specific market item based on the display group, category, and index.

## Signature

```lua
GetMarketProductPresentationIds(*[MarketDisplayGroup|#MarketDisplayGroup]* _displayGroup_, *luaindex* _topLevelIndex_, *luaindex:nilable* _categoryIndex_, *luaindex* _marketProductIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| displayGroup | [MarketDisplayGroup|#MarketDisplayGroup] | The market display group to query. |
| topLevelIndex | luaindex | The index of the top-level category. |
| categoryIndex | luaindex:nilable | The index of the subcategory. Can be nil. |
| marketProductIndex | luaindex | The index of the market product within the category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| instantUnlock | [InstantUnlockRewardType|#InstantUnlockRewardType] | The presentation ID and product ID for the specified market item. |

## Example

```lua
local displayGroup = MARKET_DISPLAY_GROUP_HOUSE_EDITOR
local id, presentationIndex = GetMarketProductPresentationIds(displayGroup, 1, ZO_NO_MARKET_SUBCATEGORY, 1)

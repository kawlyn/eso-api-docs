+++
title = "IsLTODisabledForMarketProductCategory"
api_version = "101051"
category = "General"
+++

# IsLTODisabledForMarketProductCategory

Checks whether Limited Time Offer (LTO) grouping is disabled for a specific market product category.

## Signature

```lua
IsLTODisabledForMarketProductCategory([MarketDisplayGroup|#MarketDisplayGroup] displayGroup, luaindex topLevelIndex, luaindex:nilable categoryIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| displayGroup | [MarketDisplayGroup|#MarketDisplayGroup] | The market display group to check. |
| topLevelIndex | luaindex | The top-level index of the category. |
| categoryIndex | luaindex:nilable | The specific category index to check, or nil for the top level. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isDisabled | bool | True if LTO grouping is disabled for the category, false otherwise. |

## Example

```lua
local disableLTOGrouping = IsLTODisabledForMarketProductCategory(MARKET_DISPLAY_GROUP, 1, 5)

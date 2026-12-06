+++
title = "GetNumTradingHouseSearchResultItemPreviewVariations"
api_version = "101051"
category = "General"
+++

# GetNumTradingHouseSearchResultItemPreviewVariations

Returns the number of preview variations for a specific trading house search result item.

## Signature

```lua
GetNumTradingHouseSearchResultItemPreviewVariations(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the trading house search result item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numVariations | integer | The number of preview variations available for the item. |

## Example

```lua
local numVariations = GetNumTradingHouseSearchResultItemPreviewVariations(tradingHouseIndex)

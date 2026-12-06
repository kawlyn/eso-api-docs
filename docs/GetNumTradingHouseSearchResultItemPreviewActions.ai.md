+++
title = "GetNumTradingHouseSearchResultItemPreviewActions"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetNumTradingHouseSearchResultItemPreviewActions

Returns the number of preview actions available for a specific trading house search result item variation.

## Signature

```lua
GetNumTradingHouseSearchResultItemPreviewActions(luaindex index, luaindex variation)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the trading house search result. |
| variation | luaindex | The variation index of the item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numActions | integer | The number of preview actions available. |

## Example

```lua
local numActions = GetNumTradingHouseSearchResultItemPreviewActions(tradingHouseIndex, variationIndex)

+++
title = "GetTradingHouseSearchResultItemPreviewActionDisplayName"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetTradingHouseSearchResultItemPreviewActionDisplayName

Returns the display name for a specific action associated with a trading house search result item preview.

## Signature

```lua
GetTradingHouseSearchResultItemPreviewActionDisplayName(luaindex index, luaindex variation, luaindex action)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the trading house search result. |
| variation | luaindex | The variation index of the item. |
| action | luaindex | The index of the action. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| actionDisplayName | string | The display name of the action, or an empty string if no name is found. |

## Example

```lua
local previewActionDisplayName = GetTradingHouseSearchResultItemPreviewActionDisplayName(index, variation, action)

+++
title = "GetTradingHouseSearchResultItemPreviewVariationDisplayName"
api_version = "101051"
category = "General"
+++

# GetTradingHouseSearchResultItemPreviewVariationDisplayName

Returns the display name of a specific preview variation for a trading house search result item.

## Signature

```lua
GetTradingHouseSearchResultItemPreviewVariationDisplayName(luaindex index, luaindex variation)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the trading house search result. |
| variation | luaindex | The index of the preview variation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| variationDisplayName | string | The display name of the preview variation. |

## Example

```lua
local variationName = GetTradingHouseSearchResultItemPreviewVariationDisplayName(index, variation)

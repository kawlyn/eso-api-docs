+++
title = "GetMarketProductPreviewVariationDisplayName"
api_version = "101051"
category = "General"
+++

# GetMarketProductPreviewVariationDisplayName

Returns the display name of a specific variation for a market product preview.

## Signature

```lua
GetMarketProductPreviewVariationDisplayName(integer marketProductId, luaindex variation)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The ID of the market product. |
| variation | luaindex | The index of the variation to get the display name for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| variationDisplayName | string | The display name of the variation, or an empty string if the name is not available. |

## Example

```lua
local previewVariationDisplayName = GetMarketProductPreviewVariationDisplayName(marketProductId, variationIndex)
if previewVariationDisplayName == "" then
    return tostring(variationIndex)
else
    return previewVariationDisplayName
end

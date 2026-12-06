+++
title = "CanHousingEditorPlacementPreviewMarketProduct"
api_version = "101051"
category = "General"
+++

# CanHousingEditorPlacementPreviewMarketProduct

Checks whether a specific market product can be previewed in the housing editor placement mode.

## Signature

```lua
CanHousingEditorPlacementPreviewMarketProduct(marketProductId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The ID of the market product to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canPreview | bool | True if the market product can be previewed, false otherwise. |

## Example

```lua
local canPreview = CanHousingEditorPlacementPreviewMarketProduct(marketProductId)

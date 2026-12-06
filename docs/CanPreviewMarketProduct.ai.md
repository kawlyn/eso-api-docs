+++
title = "CanPreviewMarketProduct"
api_version = "101051"
category = "General"
+++

# CanPreviewMarketProduct

Checks whether a market product can be previewed.

## Signature

```lua
CanPreviewMarketProduct(marketProductId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The ID of the market product to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPreviewable | bool | True if the market product can be previewed, false otherwise. |

## Example

```lua
local marketProductId = 12345
if CanPreviewMarketProduct(marketProductId) then
    -- Logic to display the item preview
end

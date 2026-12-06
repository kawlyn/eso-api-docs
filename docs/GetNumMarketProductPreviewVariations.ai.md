+++
title = "GetNumMarketProductPreviewVariations"
api_version = "101051"
category = "General"
+++

# GetNumMarketProductPreviewVariations

Returns the number of preview variations available for a specific market product.

## Signature

```lua
GetNumMarketProductPreviewVariations(*integer* _marketProductId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The ID of the market product to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numVariations | integer | The number of preview variations available for the market product. |

## Example

```lua
local count = GetNumMarketProductPreviewVariations(marketProductId)

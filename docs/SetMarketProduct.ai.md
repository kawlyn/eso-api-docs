+++
title = "SetMarketProduct"
api_version = "101051"
category = "General"
+++

# SetMarketProduct

Sets market product data on a tooltip control, optionally showing a hint about collectible purchasability.

## Signature

```lua
SetMarketProduct(integer marketProductId, bool showCollectiblePurchasableHint)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The ID of the market product to display. |
| showCollectiblePurchasableHint | bool | Whether to show a hint about the collectible purchasability. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ItemTooltip:SetMarketProduct(12345, true)

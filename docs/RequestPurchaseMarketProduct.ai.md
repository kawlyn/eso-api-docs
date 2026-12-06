+++
title = "RequestPurchaseMarketProduct"
api_version = "101051"
category = "General"
+++

# RequestPurchaseMarketProduct

Initiates the purchase of a market product for the player's housing.

## Signature

```lua
RequestPurchaseMarketProduct(*integer* _marketProductId_, *luaindex* _presentationIndex_, *bool* _isGift_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The unique identifier of the market product. |
| presentationIndex | luaindex | The index used to present the product. |
| isGift | bool | Whether the purchase is intended as a gift. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
RequestPurchaseMarketProduct(data.marketProductId, data.presentationIndex, isGift)

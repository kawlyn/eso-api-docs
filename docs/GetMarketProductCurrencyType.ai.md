+++
title = "GetMarketProductCurrencyType"
api_version = "101051"
category = "General"
+++

# GetMarketProductCurrencyType

Returns the currency type of a specific market product.

## Signature

```lua
GetMarketProductCurrencyType(*integer* _marketProductId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The ID of the market product. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| openSlotsNeeded | integer | The currency type of the market product. |

## Example

```lua
local currencyType = GetMarketProductCurrencyType(productId)
```

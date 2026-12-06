+++
title = "GetMarketProductMaxGiftQuantity"
api_version = "101051"
category = "General"
+++

# GetMarketProductMaxGiftQuantity

Returns the maximum number of gift copies allowed for a specific market product.

## Signature

```lua
GetMarketProductMaxGiftQuantity(integer marketProductId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The unique identifier of the market product. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| marketState | MarketState | The maximum number of gift copies allowed for the market product. |

## Example

```lua
local maxQuantity = GetMarketProductMaxGiftQuantity(12345)

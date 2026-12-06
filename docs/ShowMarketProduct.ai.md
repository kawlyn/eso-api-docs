+++
title = "ShowMarketProduct"
api_version = "101051"
category = "General"
+++

# ShowMarketProduct

Opens the market product view for the specified product ID.

## Signature

```lua
ShowMarketProduct(*integer* _marketProductId_, *[MarketOpenOperation|#MarketOpenOperation]* _source_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The ID of the market product to display. |
| source | [MarketOpenOperation|#MarketOpenOperation] | The operation type triggering the display. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ShowMarketProduct(12345, MARKET_OPEN_OPERATION_NOTIFICATION)

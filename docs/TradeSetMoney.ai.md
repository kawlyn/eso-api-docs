+++
title = "TradeSetMoney"
api_version = "101051"
category = "General"
+++

# TradeSetMoney

Sets the amount of gold for the current trade offer.

## Signature

```lua
TradeSetMoney(*integer* _amount_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| amount | integer | The amount of gold to set for the trade offer. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local tradeMoney = 1000
TradeSetMoney(tradeMoney)

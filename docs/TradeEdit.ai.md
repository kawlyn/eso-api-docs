+++
title = "TradeEdit"
api_version = "101051"
category = "General"
+++

# TradeEdit

Initiates the edit process for the trade window.

## Signature

```lua
TradeEdit()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
if self.confirm[TRADE_ME] == TRADE_CONFIRM_EDIT then
    TradeAccept()
else
    TradeEdit()
end

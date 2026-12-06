+++
title = "TradeAccept"
api_version = "101051"
category = "General"
+++

# TradeAccept

Initiates the acceptance of a trade offer in the player's trade window.

## Signature

```lua
TradeAccept()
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

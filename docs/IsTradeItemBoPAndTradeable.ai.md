+++
title = "IsTradeItemBoPAndTradeable"
api_version = "101051"
category = "General"
+++

# IsTradeItemBoPAndTradeable

Checks if a specific item in a trade window is both Bound on Pickup and Tradeable.

## Signature

```lua
IsTradeItemBoPAndTradeable(*[TradeParticipant|#TradeParticipant]* _who_, *luaindex* _tradeIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| who | [TradeParticipant|#TradeParticipant] | The participant in the trade window. |
| tradeIndex | luaindex | The index of the item in the trade window. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isBoPAndTradeable | bool | True if the item is Bound on Pickup and Tradeable, false otherwise. |

## Example

```lua
if IsTradeItemBoPAndTradeable(who, tradeIndex) then
    tradeBoPData = {
        timeRemaining = GetTradeItemBoPTimeRemainingSeconds(who, tradeIndex),
        namesString = GetTradeItemBoPTradeableDisplayNamesString(who, tradeIndex),
    }
end

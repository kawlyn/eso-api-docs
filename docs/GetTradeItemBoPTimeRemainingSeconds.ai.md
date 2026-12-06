+++
title = "GetTradeItemBoPTimeRemainingSeconds"
api_version = "101051"
category = "General"
+++

# GetTradeItemBoPTimeRemainingSeconds

Returns the number of seconds remaining until a trade item bound on pickup becomes tradeable.

## Signature

```lua
GetTradeItemBoPTimeRemainingSeconds(*[TradeParticipant|#TradeParticipant]* _who_, *luaindex* _tradeIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| who | [TradeParticipant|#TradeParticipant] | The trade participant. |
| tradeIndex | luaindex | The index of the trade item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timeRemainingS | integer | The time remaining in seconds. |

## Example

```lua
local timeRemaining = GetTradeItemBoPTimeRemainingSeconds(who, tradeIndex)

+++
title = "GetTradeItemBoPTradeableDisplayNamesString"
api_version = "101051"
category = "General"
+++

# GetTradeItemBoPTradeableDisplayNamesString

Returns a string containing the display names of tradeable Bound on Pickup items for a specific trade participant and index.

## Signature

```lua
GetTradeItemBoPTradeableDisplayNamesString(*[TradeParticipant|#TradeParticipant]* _who_, *luaindex* _tradeIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| who | [TradeParticipant|#TradeParticipant] | The trade participant. |
| tradeIndex | luaindex | The index of the trade item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| namesString | string | The display names string. |

## Example

```lua
local namesString = GetTradeItemBoPTradeableDisplayNamesString(who, tradeIndex)

+++
title = "GetTradeItemLink"
api_version = "101051"
category = "General"
+++

# GetTradeItemLink

Returns the item link for a specific trade slot.

## Signature

```lua
GetTradeItemLink(*[TradeParticipant|#TradeParticipant]* _who_, *luaindex* _tradeIndex_, *[LinkStyle|#LinkStyle]* _linkStyle_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| who | [TradeParticipant|#TradeParticipant] | The trade participant. |
| tradeIndex | luaindex | The index of the trade slot. |
| linkStyle | [LinkStyle|#LinkStyle] | The style of the link to return. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The item link string. |

## Example

```lua
local itemLink = GetTradeItemLink(TRADE_PARTICIPANT_SELF, 1, LINK_STYLE_DEFAULT)

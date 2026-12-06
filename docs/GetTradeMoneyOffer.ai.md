+++
title = "GetTradeMoneyOffer"
api_version = "101051"
category = "General"
+++

# GetTradeMoneyOffer

Returns the amount of gold offered in a trade window for the specified participant.

## Signature

```lua
GetTradeMoneyOffer(*[TradeParticipant|#TradeParticipant]* _who_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| who | [TradeParticipant|#TradeParticipant] | The trade participant to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| moneyOffer | integer | The amount of gold offered. |

## Example

```lua
local goldOffer = GetTradeMoneyOffer(TRADE_PARTICIPANT_SELF)
if goldOffer ~= 0 then
    d("Gold offered: " .. goldOffer)
end

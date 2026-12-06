+++
title = "GetTradeItemInfo"
api_version = "101051"
category = "General"
+++

# GetTradeItemInfo

Retrieves information about an item in a trade window slot.

## Signature

```lua
GetTradeItemInfo(*[TradeParticipant|#TradeParticipant]* _who_, *luaindex* _tradeIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| who | [TradeParticipant|#TradeParticipant] | The participant in the trade. |
| tradeIndex | luaindex | The index of the trade slot. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the item. |
| icon | textureName | The icon of the item. |
| stack | integer | The stack size of the item. |
| displayQuality | [ItemDisplayQuality|#ItemDisplayQuality] | The quality of the item. |
| creatorName | string | The name of the creator of the item. |
| sellPrice | integer | The sell price of the item. |
| meetsUsageRequirement | bool | Whether the item meets usage requirements. |
| equipType | [EquipType|#EquipType] | The equip type of the item. |
| itemStyleId | integer | The style ID of the item. |

## Example

```lua
local who = TRADE_ME
local tradeIndex = 1
local name, icon, stack, displayQuality, creatorName, sellPrice, meetsUsageRequirement, equipType, itemStyleId = GetTradeItemInfo(who, tradeIndex)

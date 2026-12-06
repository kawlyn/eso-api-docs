+++
title = "SetTradingHouseItem"
api_version = "101051"
category = "General"
+++

# SetTradingHouseItem

Sets the trading house item data on a tooltip for the specified trading house index.

## Signature

```lua
SetTradingHouseItem(*luaindex* _tradingHouseIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tradingHouseIndex | luaindex | The trading house index to display. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local tradingHouseIndex = ZO_Inventory_GetSlotIndex(inventorySlot)
ItemTooltip:SetTradingHouseItem(tradingHouseIndex)

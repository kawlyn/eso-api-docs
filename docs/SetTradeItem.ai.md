+++
title = "SetTradeItem"
api_version = "101051"
category = "General"
+++

# SetTradeItem

Sets the trade item information for a tooltip or control.

## Signature

```lua
SetTradeItem(*integer* _who_, *luaindex* _tradeIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| who | integer | The player or trade partner identifier. |
| tradeIndex | luaindex | The index of the trade item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ItemTooltip:SetTradeItem(TRADE_ME, ZO_Inventory_GetSlotIndex(inventorySlot))

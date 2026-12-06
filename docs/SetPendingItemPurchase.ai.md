+++
title = "SetPendingItemPurchase"
api_version = "101051"
category = "General"
+++

# SetPendingItemPurchase

Sets the item currently pending for purchase based on the provided index.

## Signature

```lua
SetPendingItemPurchase(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the item to purchase. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local tradingHouseIndex = ZO_Inventory_GetSlotIndex(inventorySlot)
SetPendingItemPurchase(tradingHouseIndex)

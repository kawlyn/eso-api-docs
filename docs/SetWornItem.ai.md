+++
title = "SetWornItem"
api_version = "101051"
category = "General"
+++

# SetWornItem

Sets the worn item information for a tooltip.

## Signature

```lua
SetWornItem(*[EquipSlot|#EquipSlot]* _equipSlot_, *[Bag|#Bag]* _bagId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| equipSlot | [EquipSlot|#EquipSlot] | None |
| bagId | [Bag|#Bag] | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local wornBag, index = ZO_Inventory_GetBagAndIndex(inventorySlot)
ItemTooltip:SetWornItem(index, wornBag)

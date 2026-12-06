+++
title = "RepairItem"
api_version = "101051"
category = "General"
+++

# RepairItem

Repairs an item in a specific bag and slot.

## Signature

```lua
RepairItem(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID containing the item. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local bag, slot = ZO_Inventory_GetBagAndIndex(inventorySlot)
RepairItem(bag, slot)

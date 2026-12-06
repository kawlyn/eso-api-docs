+++
title = "CanInteractWithItem"
api_version = "101051"
category = "General"
+++

# CanInteractWithItem

Checks whether an item in a specific slot can be interacted with.

## Signature

```lua
CanInteractWithItem(bagId, slotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canInteract | bool | True if the item can be interacted with, otherwise false. |

## Example

```lua
local bag, index = ZO_Inventory_GetBagAndIndex(inventorySlot)
local canInteractWithItem = CanInteractWithItem(bag, index)

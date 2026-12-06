+++
title = "CanStowFurnitureItem"
api_version = "101051"
category = "General"
+++

# CanStowFurnitureItem

Checks if a furniture item in a specific inventory slot can be stowed.

## Signature

```lua
CanStowFurnitureItem(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | Bag ID |
| slotIndex | integer | Slot index |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canBeStowed | bool | True if the item can be stowed, false otherwise |

## Example

```lua
local canStow = CanStowFurnitureItem(bagId, slotIndex)

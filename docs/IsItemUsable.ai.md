+++
title = "IsItemUsable"
api_version = "101051"
category = "General"
+++

# IsItemUsable

Determines if an item is usable and whether it is restricted to use from an action slot.

## Signature

```lua
IsItemUsable(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID containing the item. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| usable | bool | True if the item is usable. |
| usableOnlyFromActionSlot | bool | True if the item can only be used from an action slot. |

## Example

```lua
local usable, onlyFromActionSlot = IsItemUsable(BAG_BACKPACK, 1)

+++
title = "CanItemBeVirtual"
api_version = "101051"
category = "General"
+++

# CanItemBeVirtual

Checks if an item in a specific slot can be moved to a craft bag or is gemmable material.

## Signature

```lua
CanItemBeVirtual(bagId, slotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID containing the item. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canBeVirtualItem | bool | True if the item can be moved to a craft bag or is gemmable material, false otherwise. |

## Example

```lua
if CanItemBeVirtual(BAG_BACKPACK, 1) then
    print("Item can be moved to craft bag.")
end

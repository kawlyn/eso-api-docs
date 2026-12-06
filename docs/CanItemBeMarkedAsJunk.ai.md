+++
title = "CanItemBeMarkedAsJunk"
api_version = "101051"
category = "General"
+++

# CanItemBeMarkedAsJunk

Checks whether an item in a specific bag and slot can be marked as junk.

## Signature

```lua
CanItemBeMarkedAsJunk(bagId, slotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canBeMarkedAsJunk | bool | True if the item can be marked as junk, false otherwise. |

## Example

```lua
local bag, index = ZO_Inventory_GetBagAndIndex(inventorySlot)
if CanItemBeMarkedAsJunk(bag, index) then
    -- Logic to add the "Mark as Junk" slot action
end

+++
title = "GetSlotStackSize"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetSlotStackSize

Returns the current stack size and the maximum stack size for the item in the specified slot.

## Signature

```lua
GetSlotStackSize(bagId, slotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | Bag|#Bag | The bag identifier. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| stack | integer | The current number of items in the stack. |
| maxStack | integer | The maximum number of items that can be stacked in this slot. |

## Example

```lua
local stackSize, maxStackSize = GetSlotStackSize(self.bag, self.slotIndex)
if stackSize < maxStackSize then
    -- Logic to split or transfer items
end

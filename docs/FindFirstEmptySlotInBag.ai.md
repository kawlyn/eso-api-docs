+++
title = "FindFirstEmptySlotInBag"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# FindFirstEmptySlotInBag

Returns the index of the first empty slot in the specified bag, or nil if no slots are empty.

## Signature

```lua
FindFirstEmptySlotInBag(*[Bag|#Bag]* _bagId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The ID of the bag to search. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| slotIndex | integer:nilable | The index of the first empty slot, or nil if no slots are empty. |

## Example

```lua
local hasFreeSlot = FindFirstEmptySlotInBag(BAG_BACKPACK) ~= nil

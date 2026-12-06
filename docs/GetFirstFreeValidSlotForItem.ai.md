+++
title = "GetFirstFreeValidSlotForItem"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetFirstFreeValidSlotForItem

Returns the first free slot index for an item on a specific hotbar category.

## Signature

```lua
GetFirstFreeValidSlotForItem(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_, *[HotBarCategory|#HotBarCategory]* _hotbarCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | None |
| slotIndex | integer | None |
| hotbarCategory | [HotBarCategory|#HotBarCategory] | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| freeSlot | luaindex:nilable | None |

## Example

```lua
local validSlot = GetFirstFreeValidSlotForItem(bag, index, HOTBAR_CATEGORY_QUICKSLOT_WHEEL)

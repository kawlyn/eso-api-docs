+++
title = "FindActionSlotMatchingItem"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# FindActionSlotMatchingItem

Searches for an action slot that currently contains the item located at the specified bag and slot index within a specific hotbar category.

## Signature

```lua
FindActionSlotMatchingItem(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_, *[HotBarCategory|#HotBarCategory]* _hotbarCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier where the item is located. |
| slotIndex | integer | The specific slot index within the bag. |
| hotbarCategory | [HotBarCategory|#HotBarCategory] | The category of the hotbar to search within. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currentSlot | luaindex:nilable | The index of the action slot containing the item, or nil if no match is found. |

## Example

```lua
local currentSlot = FindActionSlotMatchingItem(BAG_BACKPACK, 1, HOTBAR_CATEGORY_QUICKSLOT_WHEEL)

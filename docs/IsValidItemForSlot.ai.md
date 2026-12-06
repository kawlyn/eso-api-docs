+++
title = "IsValidItemForSlot"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# IsValidItemForSlot

Checks if an item in a specific inventory slot can be placed into a specific action slot index on a hotbar of a specific category.

## Signature

```lua
IsValidItemForSlot(*[Bag|#Bag]* _bagId_, *integer* _bagSlotIndex_, *luaindex* _actionSlotIndex_, *[HotBarCategory|#HotBarCategory]* _hotbarCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The ID of the bag containing the item. |
| bagSlotIndex | integer | The index of the slot within the bag. |
| actionSlotIndex | luaindex | The index of the action slot on the hotbar. |
| hotbarCategory | [HotBarCategory|#HotBarCategory] | The category of the hotbar. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isValid | bool | True if the item is valid for the slot, false otherwise. |

## Example

```lua
local bagId = 0
local bagSlotIndex = 1
local actionSlotIndex = 1
local hotbarCategory = HOTBAR_CATEGORY_ABILITY
local isValid = IsValidItemForSlot(bagId, bagSlotIndex, actionSlotIndex, hotbarCategory)

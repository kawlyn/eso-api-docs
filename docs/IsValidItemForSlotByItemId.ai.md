+++
title = "IsValidItemForSlotByItemId"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# IsValidItemForSlotByItemId

Checks if a specific item ID is valid for a given action slot index and hotbar category.

## Signature

```lua
IsValidItemForSlotByItemId(*integer* _itemId_, *luaindex* _actionSlotIndex_, *[HotBarCategory|#HotBarCategory]* _hotbarCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemId | integer | The ID of the item to check. |
| actionSlotIndex | luaindex | The index of the action slot to check. |
| hotbarCategory | [HotBarCategory|#HotBarCategory] | The category of the hotbar to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| valid | bool | True if the item is valid for the slot and category, false otherwise. |

## Example

```lua
local itemId = 12345
local slotNum = 1
local hotbarCategory = HOTBAR_CATEGORY_WEAPON
local valid = IsValidItemForSlotByItemId(itemId, slotNum, hotbarCategory)
if valid then
    print("Item fits in slot")
end

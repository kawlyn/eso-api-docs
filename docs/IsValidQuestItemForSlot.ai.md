+++
title = "IsValidQuestItemForSlot"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# IsValidQuestItemForSlot

Checks if a specific quest item is valid for a given action slot and hotbar category.

## Signature

```lua
IsValidQuestItemForSlot(*integer* _questItemId_, *luaindex* _actionSlotIndex_, *[HotBarCategory|#HotBarCategory]* _hotbarCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| questItemId | integer | The ID of the quest item to check. |
| actionSlotIndex | luaindex | The index of the action slot to check. |
| hotbarCategory | [HotBarCategory|#HotBarCategory] | The category of the hotbar. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| valid | bool | True if the item is valid for the slot, false otherwise. |

## Example

```lua
local questItemId = 12345
local slotNum = 1
local hotbarCategory = HOTBAR_CATEGORY_ABILITY
local validInSlot = IsValidQuestItemForSlot(questItemId, slotNum, hotbarCategory)
if validInSlot then
    print("Item is valid for this slot")
end

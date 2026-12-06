+++
title = "GetSlotItemSound"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetSlotItemSound

Retrieves the sound category for an item in a specific action bar slot.

## Signature

```lua
GetSlotItemSound(*luaindex* _actionSlotIndex_, *[HotBarCategory|#HotBarCategory]* _hotbarCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the action bar slot. |
| hotbarCategory | [HotBarCategory|#HotBarCategory] | The category of the hotbar. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemSoundCategory | integer | The sound category associated with the item in the slot. |

## Example

```lua
local soundCategory = GetSlotItemSound(1, HOTBAR_CATEGORY_MAIN)

+++
title = "AddHotbarSlotChangeToAllocationRequest"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# AddHotbarSlotChangeToAllocationRequest

Adds a hotbar slot change to the current allocation request.

## Signature

```lua
AddHotbarSlotChangeToAllocationRequest(*luaindex* _actionSlotIndex_, *[HotBarCategory|#HotBarCategory]* _hotbarCategory_, *[ActionBarSlotType|#ActionBarSlotType]* _actionType_, *integer* _actionId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the slot on the hotbar. |
| hotbarCategory | [HotBarCategory|#HotBarCategory] | The category of the hotbar. |
| actionType | [ActionBarSlotType|#ActionBarSlotType] | The type of action in the slot. |
| actionId | integer | The unique identifier of the action. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local actionSlotIndex = 1
local hotbarCategory = HOTBAR_CATEGORY_PRIMARY
local actionType = ACTION_TYPE_SKILL
local actionId = 12345

AddHotbarSlotChangeToAllocationRequest(actionSlotIndex, hotbarCategory, actionType, actionId)

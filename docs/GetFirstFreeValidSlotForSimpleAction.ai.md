+++
title = "GetFirstFreeValidSlotForSimpleAction"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetFirstFreeValidSlotForSimpleAction

Returns the index of the first available slot for a specific action type and ID, optionally filtered by a category.

## Signature

```lua
GetFirstFreeValidSlotForSimpleAction(*[ActionBarSlotType|#ActionBarSlotType]* _actionType_, *integer* _actionId_, *[HotBarCategory|#HotBarCategory]:nilable* _hotbarCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionType | [ActionBarSlotType|#ActionBarSlotType] | The type of action to find a slot for. |
| actionId | integer | The ID of the action. |
| hotbarCategory | [HotBarCategory|#HotBarCategory]:nilable | The category to filter the search by. Can be nil. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| emptyActionSlotIndex | luaindex:nilable | The index of the first free slot, or nil if no slot is found. |

## Example

```lua
local validSlot = GetFirstFreeValidSlotForSimpleAction(ACTION_TYPE_COLLECTIBLE, collectibleId, hotbarCategory)

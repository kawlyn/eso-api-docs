+++
title = "FindActionSlotMatchingSimpleAction"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# FindActionSlotMatchingSimpleAction

Finds the index of a slot containing a specific simple action within a specified hotbar category.

## Signature

```lua
FindActionSlotMatchingSimpleAction(*[ActionBarSlotType|#ActionBarSlotType]* _actionType_, *integer* _actionId_, *[HotBarCategory|#HotBarCategory]:nilable* _hotbarCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionType | [ActionBarSlotType|#ActionBarSlotType] | The type of action to search for. |
| actionId | integer | The ID of the action. |
| hotbarCategory | [HotBarCategory|#HotBarCategory]:nilable | The category of the hotbar to search within. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currentActionSlotIndex | luaindex:nilable | The index of the action slot, or nil if the action is not found. |

## Example

```lua
local slotIndex = FindActionSlotMatchingSimpleAction(ACTION_TYPE_COLLECTIBLE, collectibleId)

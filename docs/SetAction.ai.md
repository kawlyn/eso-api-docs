+++
title = "SetAction"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# SetAction

Sets the tooltip content for a specific action bar slot.

## Signature

```lua
SetAction(*luaindex* _slotId_, *[HotBarCategory|#HotBarCategory]:nilable* _hotbarCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| slotId | luaindex | The index of the slot. |
| hotbarCategory | [HotBarCategory|#HotBarCategory]:nilable | The category of the hotbar. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
tooltip:SetAction(1, nil)

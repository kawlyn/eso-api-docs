+++
title = "SetCurrentQuickslot"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# SetCurrentQuickslot

Sets the currently active quickslot index.

## Signature

```lua
SetCurrentQuickslot(*luaindex* _actionSlotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the quickslot to set as current. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local slotIndex = 1
SetCurrentQuickslot(slotIndex)

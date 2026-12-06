+++
title = "GetCurrentQuickslot"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetCurrentQuickslot

Returns the index of the currently active quickslot slot.

## Signature

```lua
GetCurrentQuickslot()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the currently active quickslot slot. |

## Example

```lua
local slotNum = GetCurrentQuickslot()
return slotNum

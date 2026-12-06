+++
title = "GetCursorSlotIndex"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetCursorSlotIndex

Returns the index of the slot currently occupied by the cursor.

## Signature

```lua
GetCursorSlotIndex()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| slotIndex | integer:nilable | The index of the slot currently occupied by the cursor. |

## Example

```lua
local sourceSlotIndex = GetCursorSlotIndex()

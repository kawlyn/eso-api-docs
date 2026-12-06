+++
title = "GetActionSlotUnlockText"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetActionSlotUnlockText

Returns the text describing the unlock status of a specific action slot on a specific hotbar category.

## Signature

```lua
GetActionSlotUnlockText(luaindex actionSlotIndex, [HotBarCategory|#HotBarCategory] hotbarCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the action slot. |
| hotbarCategory | [HotBarCategory|#HotBarCategory] | The category of the hotbar. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| slotUnlockText | string | The text describing the unlock status of the slot. |

## Example

```lua
local unlockText = GetActionSlotUnlockText(1, HOTBAR_CATEGORY_MAIN)

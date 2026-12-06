+++
title = "GetSlotType"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetSlotType

Returns the type of action currently slotted in the specified action bar index.

## Signature

```lua
GetSlotType(luaindex actionSlotIndex, [HotBarCategory|#HotBarCategory]:nilable hotbarCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the action slot. |
| hotbarCategory | [HotBarCategory|#HotBarCategory]:nilable | The category of the hotbar. Defaults to the active hotbar if nil. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| actionType | [ActionBarSlotType|#ActionBarSlotType] | The type of action currently slotted in the specified index. |

## Example

```lua
local slotType = GetSlotType(slotId, hotbarCategory)
if slotType == ACTION_TYPE_ITEM then
    -- Handle item logic
end

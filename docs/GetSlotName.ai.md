+++
title = "GetSlotName"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetSlotName

Returns the name of the action slot at the specified index and category.

## Signature

```lua
GetSlotName(*luaindex* _actionSlotIndex_, *[HotBarCategory|#HotBarCategory]:nilable* _hotbarCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the slot. |
| hotbarCategory | [HotBarCategory|#HotBarCategory]:nilable | The category of the hotbar. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the slot. |

## Example

```lua
local name = zo_strformat(SI_TOOLTIP_ITEM_NAME, GetSlotName(physicalSlot, hotbarCategory))

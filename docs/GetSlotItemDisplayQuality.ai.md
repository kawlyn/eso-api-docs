+++
title = "GetSlotItemDisplayQuality"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetSlotItemDisplayQuality

Retrieves the display quality of the item in a specified slot on the action bar or quickslot.

## Signature

```lua
GetSlotItemDisplayQuality(luaindex actionSlotIndex, [HotBarCategory] hotbarCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the slot on the action bar or quickslot. |
| hotbarCategory | [HotBarCategory] | The category of the hotbar. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayQuality | [ItemDisplayQuality] | The display quality of the item in the slot, or nil if the slot is empty or invalid. |

## Example

```lua
local slotItemDisplayQuality = GetSlotItemDisplayQuality(i, hotbarCategory)
if slotItemDisplayQuality then
    local r, g, b = GetInterfaceColor(INTERFACE_COLOR_TYPE_ITEM_QUALITY_COLORS, slotItemDisplayQuality)
end

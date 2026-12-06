+++
title = "GetSlotItemLink"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetSlotItemLink

Returns the item link for the item in the specified action slot and hotbar category.

## Signature

```lua
GetSlotItemLink(*luaindex* _actionSlotIndex_, *[HotBarCategory|#HotBarCategory]* _hotbarCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the action slot. |
| hotbarCategory | [HotBarCategory|#HotBarCategory] | The category of the hotbar. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link string. |

## Example

```lua
local itemLink = GetSlotItemLink(slotIndex, hotbarCategory)

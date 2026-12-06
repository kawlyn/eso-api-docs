+++
title = "GetSlotCooldownInfo"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetSlotCooldownInfo

Retrieves cooldown information for a specific action slot and hotbar category.

## Signature

```lua
GetSlotCooldownInfo(*luaindex* _actionSlotIndex_, *[HotBarCategory|#HotBarCategory]:nilable* _hotbarCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the action slot. |
| hotbarCategory | [HotBarCategory|#HotBarCategory]:nilable | The category of the hotbar. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| remain | integer | The remaining cooldown time in milliseconds. |
| duration | integer | The total cooldown duration in milliseconds. |
| global | bool | Whether the cooldown is a global cooldown. |
| globalSlotType | [ActionBarSlotType|#ActionBarSlotType] | The type of the global cooldown slot. |

## Example

```lua
local remain, duration, isGlobal, slotType = GetSlotCooldownInfo(1, HOTBAR_CATEGORY_MAIN)
if remain > 0 then
    print("Cooldown remaining: " .. remain)
end

+++
title = "IsActionSlotRestricted"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# IsActionSlotRestricted

Checks whether a specific action slot is restricted.

## Signature

```lua
IsActionSlotRestricted(luaindex actionSlotIndex, [HotBarCategory|#HotBarCategory]:nilable hotbarCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the action slot. |
| hotbarCategory | [HotBarCategory|#HotBarCategory]:nilable | The category of the hotbar. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| locked | bool | True if the slot is restricted, false otherwise. |

## Example

```lua
if IsSlotUsed(slotNum, hotbarCategory) and not IsActionSlotRestricted(slotNum, hotbarCategory) then
    ClearMenu()
    AddMenuItem(GetString(SI_ABILITY_ACTION_CLEAR_SLOT), function() ClearAbilitySlot(slotNum, hotbarCategory) end)
end

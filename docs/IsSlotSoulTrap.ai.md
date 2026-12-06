+++
title = "IsSlotSoulTrap"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# IsSlotSoulTrap

Checks whether the specified action slot is a soul trap ability.

## Signature

```lua
IsSlotSoulTrap(*luaindex* _actionSlotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the action slot to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isSoulTrap | bool | True if the slot is a soul trap ability, false otherwise. |

## Example

```lua
local isSoulGemAbility = IsSlotSoulTrap(slotNum)
if isSoulGemAbility and not DoesInventoryContainEmptySoulGem() then
    soulGemFailure = true
end

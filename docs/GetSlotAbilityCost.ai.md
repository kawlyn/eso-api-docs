+++
title = "GetSlotAbilityCost"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetSlotAbilityCost

Retrieves the cost of an ability in a specific action bar slot based on the provided mechanic type and hotbar category.

## Signature

```lua
GetSlotAbilityCost(luaindex actionSlotIndex, [CombatMechanicFlags] mechanicType, [HotBarCategory]:nilable hotbarCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the slot on the action bar. |
| mechanicType | [CombatMechanicFlags] | The combat mechanic type of the ability. |
| hotbarCategory | [HotBarCategory]:nilable | The category of the hotbar. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityCost | integer | The cost of the ability in the specified slot. |

## Example

```lua
local ultimateCost = GetSlotAbilityCost(ACTION_BAR_ULTIMATE_SLOT_INDEX + 1, COMBAT_MECHANIC_FLAGS_ULTIMATE)

+++
title = "GetAbilityCost"
api_version = "101051"
category = "General"
+++

# GetAbilityCost

Returns the cost of an ability for a specific mechanic flag and caster unit.

## Signature

```lua
GetAbilityCost(*integer* _abilityId_, *[CombatMechanicFlags|#CombatMechanicFlags]* _mechanicFlag_, *integer:nilable* _overrideRank_, *string* _casterUnitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability. |
| mechanicFlag | [CombatMechanicFlags|#CombatMechanicFlags] | The specific mechanic flag to query. |
| overrideRank | integer:nilable | The rank of the ability to query. |
| casterUnitTag | string | The unit tag of the caster. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| cost | integer | The cost of the ability for the specified mechanic and caster. |

## Example

```lua
local cost = GetAbilityCost(12345, COMBAT_MECHANIC_FLAG_MAGICKA, 1, "player")
print(cost)

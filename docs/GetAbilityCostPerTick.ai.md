+++
title = "GetAbilityCostPerTick"
api_version = "101051"
category = "General"
+++

# GetAbilityCostPerTick

Returns the cost per tick for a specific mechanic of an ability.

## Signature

```lua
GetAbilityCostPerTick(*integer* _abilityId_, *[CombatMechanicFlags|#CombatMechanicFlags]* _mechanic_, *integer:nilable* _overrideRank_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability. |
| mechanic | [CombatMechanicFlags|#CombatMechanicFlags] | The specific mechanic flag to query. |
| overrideRank | integer:nilable | The rank of the ability to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| costPerTick | integer | The cost per tick for the specified mechanic. |

## Example

```lua
local cost = GetAbilityCostPerTick(abilityId, mechanic, overrideRank)

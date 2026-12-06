+++
title = "GetAbilityBaseCostInfo"
api_version = "101051"
category = "General"
+++

# GetAbilityBaseCostInfo

Retrieves the base cost, mechanic flags, and whether the cost is charged per tick for a specific ability.

## Signature

```lua
GetAbilityBaseCostInfo(*integer* _abilityId_, *integer:nilable* _overrideRank_, *string* _casterUnitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability. |
| overrideRank | integer:nilable | The rank of the ability to query. |
| casterUnitTag | string | The unit tag of the caster. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| baseCost | integer:nilable | The base cost of the ability. |
| mechanicFlags | [CombatMechanicFlags|#CombatMechanicFlags]:nilable | The mechanic flags associated with the ability. |
| isCostChargedPerTick | bool:nilable | True if the cost is charged per tick. |

## Example

```lua
local costAbility = GetCurrentChainedAbility(abilityId)
local baseCost, mechanicFlags, isCostChargedPerTick = GetAbilityBaseCostInfo(costAbility, overrideActiveRank, "player")
if baseCost == 0 or isCostChargedPerTick == true then
    -- Logic to handle zero cost or per-tick costs
end

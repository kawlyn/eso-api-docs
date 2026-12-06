+++
title = "GetAbilityDerivedStatAndEffectByIndex"
api_version = "101051"
category = "General"
+++

# GetAbilityDerivedStatAndEffectByIndex

Retrieves the type and value of a specific derived stat for a given ability.

## Signature

```lua
GetAbilityDerivedStatAndEffectByIndex(*integer* _abilityId_, *luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability. |
| index | luaindex | The index of the derived stat to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| derivedStat | [DerivedStats|#DerivedStats] | The type of the derived stat. |
| effect | integer | The value of the effect. |

## Example

```lua
local numStatsForAbility = GetAbilityNumDerivedStats(abilityId)
for i = 1, numStatsForAbility do
    local statType, effectValue = GetAbilityDerivedStatAndEffectByIndex(abilityId, i)
end

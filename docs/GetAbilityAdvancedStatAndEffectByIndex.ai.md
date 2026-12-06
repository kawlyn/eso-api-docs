+++
title = "GetAbilityAdvancedStatAndEffectByIndex"
api_version = "101051"
category = "General"
+++

# GetAbilityAdvancedStatAndEffectByIndex

Retrieves the advanced stat type, display format, and effect value for a specific advanced stat slot within an ability.

## Signature

```lua
GetAbilityAdvancedStatAndEffectByIndex(*integer* _abilityId_, *luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability. |
| index | luaindex | The index of the advanced stat to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| advancedStat | [AdvancedStatDisplayType|#AdvancedStatDisplayType] | The type of the advanced stat. |
| displayFormat | [AdvancedStatDisplayFormat|#AdvancedStatDisplayFormat] | The format used to display the stat. |
| effect | integer | The effect value of the stat. |

## Example

```lua
local abilityId = 12345
local numStats = GetAbilityNumAdvancedStats(abilityId)
for i = 1, numStats do
    local statType, statFormat, effectValue = GetAbilityAdvancedStatAndEffectByIndex(abilityId, i)
    -- Process statType, statFormat, and effectValue
end

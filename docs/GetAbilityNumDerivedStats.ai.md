+++
title = "GetAbilityNumDerivedStats"
api_version = "101051"
category = "General"
+++

# GetAbilityNumDerivedStats

Returns the number of derived stats for the specified ability.

## Signature

```lua
GetAbilityNumDerivedStats(*integer* _abilityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numDerivedStats | integer | The number of derived stats for the ability. |

## Example

```lua
local abilityId = 12345
local numStats = GetAbilityNumDerivedStats(abilityId)
for i = 1, numStats do
    local statType, effectValue = GetAbilityDerivedStatAndEffectByIndex(abilityId, i)
end

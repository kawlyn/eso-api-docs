+++
title = "GetAbilityNumAdvancedStats"
api_version = "101051"
category = "General"
+++

# GetAbilityNumAdvancedStats

Returns the number of advanced stats associated with the specified ability ID.

## Signature

```lua
GetAbilityNumAdvancedStats(*integer* _abilityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numAdvancedStats | integer | The count of advanced stats for the ability. |

## Example

```lua
local abilityId = 12345
local numAdvancedStats = GetAbilityNumAdvancedStats(abilityId)
for i = 1, numAdvancedStats do
    local statType, statFormat, effectValue = GetAbilityAdvancedStatAndEffectByIndex(abilityId, i)
end

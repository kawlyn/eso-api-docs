+++
title = "GetAbilityRange"
api_version = "101051"
category = "General"
+++

# GetAbilityRange

Retrieves the minimum and maximum combat range in centimeters for a specific ability, optionally using a custom rank and caster unit.

## Signature

```lua
GetAbilityRange(*integer* _abilityId_, *integer:nilable* _overrideRank_, *string* _casterUnitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability. |
| overrideRank | integer:nilable | An optional rank to override the default rank. |
| casterUnitTag | string | The unit tag of the caster. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| minRangeCM | integer:nilable | The minimum range in centimeters. |
| maxRangeCM | integer:nilable | The maximum range in centimeters. |

## Example

```lua
local minRangeCM, maxRangeCM = GetAbilityRange(abilityId, overrideActiveRank, overrideCasterUnitTag)

+++
title = "GetAbilityRadius"
api_version = "101051"
category = "General"
+++

# GetAbilityRadius

Returns the radius of an ability in centimeters for a specific caster.

## Signature

```lua
GetAbilityRadius(*integer* _abilityId_, *integer:nilable* _overrideRank_, *string* _casterUnitTag_)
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
| radius | integer:nilable | The radius of the ability in centimeters, or nil if the ability has no radius. |

## Example

```lua
local radiusCM = GetAbilityRadius(abilityId, overrideActiveRank, overrideCasterUnitTag)
local radiusM = radiusCM and FormatFloatRelevantFraction(radiusCM / 100) or UNKNOWN_STAT_VALUE_TEXT

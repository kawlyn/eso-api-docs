+++
title = "GetAbilityAngleDistance"
api_version = "101051"
category = "General"
+++

# GetAbilityAngleDistance

Retrieves the angle distance value for a specific ability, which is used to calculate the area width displayed in tooltips.

## Signature

```lua
GetAbilityAngleDistance(*integer* _abilityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| angleDistance | integer:nilable | The angle distance value in centimeters, or nil if not applicable. |

## Example

```lua
local angleDistanceCM = GetAbilityAngleDistance(abilityId)
local areaWidthM = angleDistanceCM and FormatFloatRelevantFraction(angleDistanceCM * 2 / 100) or UNKNOWN_STAT_VALUE_TEXT

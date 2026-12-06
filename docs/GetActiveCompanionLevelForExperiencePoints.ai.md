+++
title = "GetActiveCompanionLevelForExperiencePoints"
api_version = "101051"
category = "General"
+++

# GetActiveCompanionLevelForExperiencePoints

Calculates the companion's level based on the provided experience points and starting level.

## Signature

```lua
GetActiveCompanionLevelForExperiencePoints(*integer* _numXP_, *integer:nilable* _startingLevel_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| numXP | integer | The experience points to calculate the level for. |
| startingLevel | integer:nilable | The level to start calculating from. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| level | integer | The calculated level. |

## Example

```lua
local currentLevel = GetActiveCompanionLevelForExperiencePoints(currentExperience, previousLevel)

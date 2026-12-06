+++
title = "GetNumExperiencePointsInLevel"
api_version = "101051"
category = "General"
+++

# GetNumExperiencePointsInLevel

Returns the total experience points required to reach the next level for a specified level.

## Signature

```lua
GetNumExperiencePointsInLevel(*integer* _level_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| level | integer | The level to check for required experience points. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numXP | integer:nilable | The total experience points required to reach the next level, or nil if the level is invalid. |

## Example

```lua
local currentLevel = GetUnitLevel("player")
local totalXP = GetNumExperiencePointsInLevel(currentLevel)

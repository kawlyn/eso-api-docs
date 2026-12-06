+++
title = "GetNumExperiencePointsInCompanionLevel"
api_version = "101051"
category = "General"
+++

# GetNumExperiencePointsInCompanionLevel

Returns the total experience points required to reach a specific companion level.

## Signature

```lua
GetNumExperiencePointsInCompanionLevel(*integer* _level_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| level | integer | The companion level to check for required experience points. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numXP | integer:nilable | The total experience points required to reach the specified level, or nil if the level is the maximum. |

## Example

```lua
local nextLevel = 5
local xpNeeded = GetNumExperiencePointsInCompanionLevel(nextLevel) or 0

+++
title = "GetSkillPointsAwardedForLevel"
api_version = "101051"
category = "General"
+++

# GetSkillPointsAwardedForLevel

Returns the number of skill points awarded for a specific level.

## Signature

```lua
GetSkillPointsAwardedForLevel(*integer* _level_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| level | integer | The level to check for awarded skill points. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numSkillPoints | integer | The number of skill points awarded for the specified level. |

## Example

```lua
local skillPoints = GetSkillPointsAwardedForLevel(level)
if skillPoints > 0 then
    -- Display reward
end

+++
title = "GetNumAttainSkillLineRanksInAchievement"
api_version = "101051"
category = "General"
+++

# GetNumAttainSkillLineRanksInAchievement

Returns the number of attainable skill line ranks associated with the specified achievement.

## Signature

```lua
GetNumAttainSkillLineRanksInAchievement(*integer* _achievementId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The ID of the achievement to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numAttainSkillLineRanks | integer | The number of attainable skill line ranks. |

## Example

```lua
if GetNumAttainSkillLineRanksInAchievement(achievementId) > 0 then
    -- Logic for attainable skill line ranks
end

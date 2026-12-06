+++
title = "SetTrackedAchievement"
api_version = "101051"
category = "General"
+++

# SetTrackedAchievement

Sets the currently tracked achievement. Passing 0 untracks the current achievement.

## Signature

```lua
SetTrackedAchievement(*integer* _achievementId_, *luaindex:nilable* _criterionIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The ID of the achievement to track. Passing 0 untracks the current achievement. |
| criterionIndex | luaindex:nilable | The index of the criterion to track within the achievement. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local achievementId, criterionIndex = GetTrackedAchievement()
if achievementId == targetAchievementId then
    SetTrackedAchievement(0)
else
    SetTrackedAchievement(targetAchievementId)
end

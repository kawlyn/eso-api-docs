+++
title = "SetAchievement"
api_version = "101051"
category = "General"
+++

# SetAchievement

Sets the achievement to display in the AchievementTooltip control.

## Signature

```lua
SetAchievement(*integer* _achievementId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The ID of the achievement to display. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
AchievementTooltip:SetAchievement(12345)

+++
title = "GetAchievementInfo"
api_version = "101051"
category = "General"
+++

# GetAchievementInfo

Returns information about an achievement, including its name, description, points, icon, completion status, and completion date and time.

## Signature

```lua
GetAchievementInfo(*integer* _achievementId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The unique identifier of the achievement. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the achievement. |
| description | string | The description of the achievement. |
| points | integer | The number of points awarded for the achievement. |
| icon | textureName | The texture path for the achievement icon. |
| completed | bool | True if the achievement is completed. |
| date | string | The date the achievement was completed. |
| time | string | The time the achievement was completed. |

## Example

```lua
local name, description, points, icon, completed, date, time = GetAchievementInfo(achievementId)

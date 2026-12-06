+++
title = "GetAchievementProgress"
api_version = "101051"
category = "General"
+++

# GetAchievementProgress

Retrieves the current progress value for a specific achievement.

## Signature

```lua
GetAchievementProgress(*integer* _achievementId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The ID of the achievement to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| progress | id64 | The current progress value of the achievement. |

## Example

```lua
local progress = GetAchievementProgress(12345)

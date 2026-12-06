+++
title = "GetPreviousAchievementInLine"
api_version = "101051"
category = "General"
+++

# GetPreviousAchievementInLine

Returns the ID of the previous achievement in the same line as the specified achievement ID.

## Signature

```lua
GetPreviousAchievementInLine(achievementId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The ID of the achievement to find the previous one in its line. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| previousAchievementId | integer | The ID of the previous achievement in the same line, or 0 if none exists. |

## Example

```lua
local previousInLine = GetPreviousAchievementInLine(achievementId)

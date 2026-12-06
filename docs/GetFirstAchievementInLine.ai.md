+++
title = "GetFirstAchievementInLine"
api_version = "101051"
category = "General"
+++

# GetFirstAchievementInLine

Returns the ID of the first achievement in a line if the provided achievement ID is part of a line, otherwise returns 0.

## Signature

```lua
GetFirstAchievementInLine(*integer* _achievementId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The ID of the achievement to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| firstAchievementId | integer | The ID of the first achievement in the line if the input is part of a line, otherwise 0. |

## Example

```lua
local baseAchievementId = GetFirstAchievementInLine(achievementId)
if baseAchievementId == 0 then
    baseAchievementId = achievementId
end

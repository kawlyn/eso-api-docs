+++
title = "GetNextAchievementInLine"
api_version = "101051"
category = "General"
+++

# GetNextAchievementInLine

Returns the ID of the next achievement in a line given the ID of the current achievement.

## Signature

```lua
GetNextAchievementInLine(*integer* _achievementId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The ID of the current achievement in a line. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nextAchievementId | integer | The ID of the next achievement in the line, or 0 if there is no next achievement. |

## Example

```lua
local currentAchievementId = 12345
local nextAchievementId = GetNextAchievementInLine(currentAchievementId)
if nextAchievementId ~= 0 then
    print("Next achievement ID: " .. nextAchievementId)
end

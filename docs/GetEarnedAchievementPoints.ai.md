+++
title = "GetEarnedAchievementPoints"
api_version = "101051"
category = "General"
+++

# GetEarnedAchievementPoints

Returns the total number of achievement points the player has earned.

## Signature

```lua
GetEarnedAchievementPoints()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| points | integer | The total number of achievement points the player has earned. |

## Example

```lua
local earnedPoints = GetEarnedAchievementPoints()
print("You have earned " .. earnedPoints .. " achievement points.")

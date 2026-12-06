+++
title = "GetRecentlyCompletedAchievements"
api_version = "101051"
category = "General"
+++

# GetRecentlyCompletedAchievements

Retrieves a list of recently completed achievement IDs.

## Signature

```lua
GetRecentlyCompletedAchievements(*integer* _numAchievementsToGet_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| numAchievementsToGet | integer | The number of achievements to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The ID of a recently completed achievement. |

## Example

```lua
local recentAchievements = { GetRecentlyCompletedAchievements(NUM_RECENT_ACHIEVEMENTS_TO_SHOW) }
for i = 1, NUM_RECENT_ACHIEVEMENTS_TO_SHOW do
    local achievementId = recentAchievements[i]
end

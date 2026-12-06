+++
title = "GetActiveSpectacleEventFeaturedAchievementsId"
api_version = "101051"
category = "General"
+++

# GetActiveSpectacleEventFeaturedAchievementsId

Returns the achievement ID for a specific featured achievement slot within an active spectacle event.

## Signature

```lua
GetActiveSpectacleEventFeaturedAchievementsId(integer activeSpectacleEventId, luaindex achievementIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activeSpectacleEventId | integer | The ID of the active spectacle event. |
| achievementIndex | luaindex | The index of the featured achievement to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The achievement ID of the featured achievement at the specified index. |

## Example

```lua
local achievementId = GetActiveSpectacleEventFeaturedAchievementsId(self.activeSpectacleEventId, 1)

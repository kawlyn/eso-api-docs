+++
title = "GetActiveSpectacleEventNumFeaturedAchievements"
api_version = "101051"
category = "General"
+++

# GetActiveSpectacleEventNumFeaturedAchievements

Returns the number of featured achievements associated with the specified active spectacle event.

## Signature

```lua
GetActiveSpectacleEventNumFeaturedAchievements(*integer* _activeSpectacleEventId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activeSpectacleEventId | integer | The ID of the active spectacle event. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numFeaturedAchievements | integer | The number of featured achievements for the event. |

## Example

```lua
local numAchievements = GetActiveSpectacleEventNumFeaturedAchievements(spectacleEventId)

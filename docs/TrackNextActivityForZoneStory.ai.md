+++
title = "TrackNextActivityForZoneStory"
api_version = "101051"
category = "General"
+++

# TrackNextActivityForZoneStory

Attempts to find and track the next activity for a specific zone story based on the provided completion type and index, optionally setting the map navigation target.

## Signature

```lua
TrackNextActivityForZoneStory(*integer* _zoneId_, *[ZoneCompletionType|#ZoneCompletionType]:nilable* _zoneCompletionType_, *luaindex:nilable* _zoneCompletionTypeIndex_, *bool* _setAutoMapNavigationTarget_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The ID of the zone. |
| zoneCompletionType | [ZoneCompletionType|#ZoneCompletionType]:nilable | The type of zone completion to track. |
| zoneCompletionTypeIndex | luaindex:nilable | The index of the completion type. |
| setAutoMapNavigationTarget | bool | Whether to set the map navigation target to the tracked activity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| foundActivityToTrack | bool | True if an activity was found to track, false otherwise. |

## Example

```lua
local zoneId = 1
local completionType = ZONE_COMPLETION_TYPE_DUNGEONS
local completionIndex = 0
local setAutoMapNavigationTarget = true
local foundActivityToTrack = TrackNextActivityForZoneStory(zoneId, completionType, completionIndex, setAutoMapNavigationTarget)

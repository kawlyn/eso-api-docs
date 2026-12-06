+++
title = "GetTrackedZoneStoryActivityInfo"
api_version = "101051"
category = "General"
+++

# GetTrackedZoneStoryActivityInfo

Returns the ID, completion type, and activity ID of the currently tracked zone story activity.

## Signature

```lua
GetTrackedZoneStoryActivityInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The ID of the zone for the tracked activity. |
| zoneCompletionType | ZoneCompletionType | The completion type of the zone story activity. |
| activityId | integer | The ID of the specific activity being tracked. |

## Example

```lua
local zoneId, completionType, activityId = GetTrackedZoneStoryActivityInfo()
if zoneId ~= 0 then
    -- Logic to process the tracked zone story activity
end

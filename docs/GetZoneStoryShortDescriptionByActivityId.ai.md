+++
title = "GetZoneStoryShortDescriptionByActivityId"
api_version = "101051"
category = "General"
+++

# GetZoneStoryShortDescriptionByActivityId

Returns the short description for a specific zone story activity based on the provided zone ID, completion type, and activity ID.

## Signature

```lua
GetZoneStoryShortDescriptionByActivityId(*integer* _zoneId_, *[ZoneCompletionType|#ZoneCompletionType]* _zoneCompletionType_, *integer* _activityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The ID of the zone. |
| zoneCompletionType | [ZoneCompletionType|#ZoneCompletionType] | The type of zone completion. |
| activityId | integer | The ID of the activity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The short description of the zone story activity. |

## Example

```lua
local zoneId, completionType, activityId = GetTrackedZoneStoryActivityInfo()
if zoneId ~= 0 then
    local subLabelText = GetZoneStoryShortDescriptionByActivityId(zoneId, completionType, activityId)
end

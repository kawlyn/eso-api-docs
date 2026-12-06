+++
title = "GetNormalizedPositionForZoneStoryActivityId"
api_version = "101051"
category = "General"
+++

# GetNormalizedPositionForZoneStoryActivityId

Calculates the normalized position, radius, and visibility status for a zone story activity pin on the world map.

## Signature

```lua
GetNormalizedPositionForZoneStoryActivityId(*integer* _zoneId_, *[ZoneCompletionType|#ZoneCompletionType]* _zoneCompletionType_, *integer* _activityId_)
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
| normalizedX | number | The normalized X coordinate. |
| normalizedZ | number | The normalized Z coordinate. |
| normalizedRadius | number | The normalized radius of the pin. |
| isInCurrentMap | bool | True if the activity is in the current map. |

## Example

```lua
local normalizedX, normalizedZ, normalizedRadius, isInCurrentMap = GetNormalizedPositionForZoneStoryActivityId(zoneId, zoneCompletionType, activityId)
if isInCurrentMap then
    -- Logic to display the pin
end

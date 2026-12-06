+++
title = "GetZoneActivityIdForZoneCompletionType"
api_version = "101051"
category = "General"
+++

# GetZoneActivityIdForZoneCompletionType

Retrieves the activity ID for a specific zone, completion type, and index.

## Signature

```lua
GetZoneActivityIdForZoneCompletionType(*integer* _zoneId_, *[ZoneCompletionType|#ZoneCompletionType]* _zoneCompletionType_, *luaindex* _activitiyIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The ID of the zone. |
| zoneCompletionType | [ZoneCompletionType|#ZoneCompletionType] | The type of zone completion. |
| activitiyIndex | luaindex | The index of the activity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| activityId | integer | The ID of the activity. |

## Example

```lua
local zoneId = 1
local i = 1
local achievementId = GetZoneActivityIdForZoneCompletionType(zoneId, ZONE_COMPLETION_TYPE_FEATURED_ACHIEVEMENTS, i)

+++
title = "GetNumZoneActivitiesForZoneCompletionTypeAndIndex"
api_version = "101051"
category = "General"
+++

# GetNumZoneActivitiesForZoneCompletionTypeAndIndex

Returns the number of zone activities for a specific zone, completion type, and optional index.

## Signature

```lua
GetNumZoneActivitiesForZoneCompletionTypeAndIndex(*integer* _zoneId_, *[ZoneCompletionType|#ZoneCompletionType]* _zoneCompletionType_, *luaindex:nilable* _zoneCompletionTypeIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The ID of the zone. |
| zoneCompletionType | [ZoneCompletionType|#ZoneCompletionType] | The type of zone activity completion. |
| zoneCompletionTypeIndex | luaindex:nilable | The index of the zone activity completion type. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numActivities | integer | The number of zone activities. |

## Example

```lua
local numZoneActivitiesForCompletionType = GetNumZoneActivitiesForZoneCompletionTypeAndIndex(zoneData.id, completionType)
if numZoneActivitiesForCompletionType > 0 then
    -- Logic to handle activities
end

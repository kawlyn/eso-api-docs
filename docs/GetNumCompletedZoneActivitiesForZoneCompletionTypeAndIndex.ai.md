+++
title = "GetNumCompletedZoneActivitiesForZoneCompletionTypeAndIndex"
api_version = "101051"
category = "General"
+++

# GetNumCompletedZoneActivitiesForZoneCompletionTypeAndIndex

Returns the number of completed zone activities for a specific zone, type, and index.

## Signature

```lua
GetNumCompletedZoneActivitiesForZoneCompletionTypeAndIndex(*integer* _zoneId_, *[ZoneCompletionType|#ZoneCompletionType]* _zoneCompletionType_, *luaindex:nilable* _zoneCompletionTypeIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | None |
| zoneCompletionType | [ZoneCompletionType|#ZoneCompletionType] | None |
| zoneCompletionTypeIndex | luaindex:nilable | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numCompletedActivities | integer | None |

## Example

```lua
local numCompletedActivities = GetNumCompletedZoneActivitiesForZoneCompletionTypeAndIndex(zoneId, completionType, completionIndex)

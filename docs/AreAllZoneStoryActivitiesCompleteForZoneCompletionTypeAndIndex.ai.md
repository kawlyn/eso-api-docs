+++
title = "AreAllZoneStoryActivitiesCompleteForZoneCompletionTypeAndIndex"
api_version = "101051"
category = "General"
+++

# AreAllZoneStoryActivitiesCompleteForZoneCompletionTypeAndIndex

Checks if all story activities for a specific zone, completion type, and index are complete.

## Signature

```lua
AreAllZoneStoryActivitiesCompleteForZoneCompletionTypeAndIndex(zoneId, zoneCompletionType, completionIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The ID of the zone. |
| zoneCompletionType | [ZoneCompletionType|#ZoneCompletionType] | The type of zone completion. |
| completionIndex | luaindex:nilable | The index of the completion. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isComplete | bool | True if all activities are complete, false otherwise. |

## Example

```lua
return AreAllZoneStoryActivitiesCompleteForZoneCompletionTypeAndIndex(zoneId, completionType, completionIndex)

+++
title = "GetNumUnblockedZoneStoryActivitiesForZoneCompletionTypeAndIndex"
api_version = "101051"
category = "General"
+++

# GetNumUnblockedZoneStoryActivitiesForZoneCompletionTypeAndIndex

Returns the number of unblocked zone story activities and an error string ID for a specific zone, completion type, and index.

## Signature

```lua
GetNumUnblockedZoneStoryActivitiesForZoneCompletionTypeAndIndex(zoneId, zoneCompletionType, zoneCompletionTypeIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer |  |
| zoneCompletionType | [ZoneCompletionType|#ZoneCompletionType] |  |
| zoneCompletionTypeIndex | luaindex:nilable |  |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numUnblockedActivities | integer |  |
| blockingBranchErrorStringId | integer |  |

## Example

```lua
local numUnblockedActivities, blockingBranchErrorStringId = GetNumUnblockedZoneStoryActivitiesForZoneCompletionTypeAndIndex(zoneId, completionType, completionIndex)

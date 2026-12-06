+++
title = "IsZoneStoryActivityComplete"
api_version = "101051"
category = "General"
+++

# IsZoneStoryActivityComplete

Checks whether a specific zone story activity is complete.

## Signature

```lua
IsZoneStoryActivityComplete(zoneId, zoneCompletionType, activityIndex, zoneCompletionTypeIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The unique identifier of the zone. |
| zoneCompletionType | [ZoneCompletionType|#ZoneCompletionType] | The type of zone completion (e.g., main story). |
| activityIndex | luaindex | The index of the activity within the zone. |
| zoneCompletionTypeIndex | integer | The index of the completion type. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isActivityComplete | bool | True if the activity is complete, false otherwise. |

## Example

```lua
local isComplete = IsZoneStoryActivityComplete(zoneId, completionType, activityIndex, completionIndex)
if isComplete then
    -- Handle completed activity
end

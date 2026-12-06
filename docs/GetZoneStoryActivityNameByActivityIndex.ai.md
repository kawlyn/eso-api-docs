+++
title = "GetZoneStoryActivityNameByActivityIndex"
api_version = "101051"
category = "General"
+++

# GetZoneStoryActivityNameByActivityIndex

Returns the localized name of a zone story activity based on the provided indices.

## Signature

```lua
GetZoneStoryActivityNameByActivityIndex(*integer* _zoneId_, *[ZoneCompletionType|#ZoneCompletionType]* _zoneCompletionType_, *luaindex* _activityIndex_, *integer* _zoneCompletionTypeIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The ID of the zone. |
| zoneCompletionType | [ZoneCompletionType|#ZoneCompletionType] | The type of zone completion. |
| activityIndex | luaindex | The index of the activity. |
| zoneCompletionTypeIndex | integer | The index of the zone completion type. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The localized name of the zone story activity. |

## Example

```lua
local zoneId = 1
local completionType = ZONE_COMPLETION_TYPE_MAIN
local completionIndex = 0
local numActivities = 5

for i = 1, numActivities do
    local name = GetZoneStoryActivityNameByActivityIndex(zoneId, completionType, i, completionIndex)
    print(name)
end

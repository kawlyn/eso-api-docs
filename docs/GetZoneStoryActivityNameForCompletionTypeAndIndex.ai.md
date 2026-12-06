+++
title = "GetZoneStoryActivityNameForCompletionTypeAndIndex"
api_version = "101051"
category = "General"
+++

# GetZoneStoryActivityNameForCompletionTypeAndIndex

Returns the name of a zone story activity based on the zone ID, completion type, and index.

## Signature

```lua
GetZoneStoryActivityNameForCompletionTypeAndIndex(*integer* _zoneId_, *[ZoneCompletionType|#ZoneCompletionType]* _zoneCompletionType_, *luaindex* _zoneCompletionTypeIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The ID of the zone. |
| zoneCompletionType | [ZoneCompletionType|#ZoneCompletionType] | The type of zone story completion. |
| zoneCompletionTypeIndex | luaindex | The index of the activity within the completion type. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the zone story activity. |

## Example

```lua
local completionTypeUsesIndex = DoesZoneStoryActivityCompletionTypeUseIndex(completionType)
local tooltipTitleText
if completionTypeUsesIndex then
    tooltipTitleText = GetZoneStoryActivityNameForCompletionTypeAndIndex(zoneId, completionType, completionIndex)
end

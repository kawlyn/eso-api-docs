+++
title = "GetZoneStoryActivityDescriptionForCompletionTypeAndIndex"
api_version = "101051"
category = "General"
+++

# GetZoneStoryActivityDescriptionForCompletionTypeAndIndex

Returns the description text for a specific zone story activity based on the completion type and index.

## Signature

```lua
GetZoneStoryActivityDescriptionForCompletionTypeAndIndex(*integer* _zoneId_, *[ZoneCompletionType|#ZoneCompletionType]* _zoneCompletionType_, *luaindex* _zoneCompletionTypeIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The ID of the zone. |
| zoneCompletionType | [ZoneCompletionType|#ZoneCompletionType] | The type of zone story completion. |
| zoneCompletionTypeIndex | luaindex | The index of the specific activity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The description string of the activity. |

## Example

```lua
local description = GetZoneStoryActivityDescriptionForCompletionTypeAndIndex(zoneId, completionType, completionIndex)
activityCompletionTooltipInfo.textControl:SetText(description)

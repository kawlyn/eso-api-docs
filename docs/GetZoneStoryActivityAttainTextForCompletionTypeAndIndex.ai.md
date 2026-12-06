+++
title = "GetZoneStoryActivityAttainTextForCompletionTypeAndIndex"
api_version = "101051"
category = "General"
+++

# GetZoneStoryActivityAttainTextForCompletionTypeAndIndex

Retrieves the text describing the attainability status of a zone story activity for a specific completion type and index.

## Signature

```lua
GetZoneStoryActivityAttainTextForCompletionTypeAndIndex(*integer* _zoneId_, *[ZoneCompletionType|#ZoneCompletionType]* _zoneCompletionType_, *luaindex* _zoneCompletionTypeIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The ID of the zone. |
| zoneCompletionType | [ZoneCompletionType|#ZoneCompletionType] | The type of completion to check. |
| zoneCompletionTypeIndex | luaindex | The index of the completion type. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| text | string | The attainability text string. |

## Example

```lua
local additionalInfoDisplayText = GetZoneStoryActivityAttainTextForCompletionTypeAndIndex(zoneId, completionType, completionIndex)

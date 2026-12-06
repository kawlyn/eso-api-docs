+++
title = "GetZoneStoryActivityIconForCompletionTypeAndIndex"
api_version = "101051"
category = "General"
+++

# GetZoneStoryActivityIconForCompletionTypeAndIndex

Returns the icon file for a zone story activity based on the zone ID, completion type, and index.

## Signature

```lua
GetZoneStoryActivityIconForCompletionTypeAndIndex(*integer* _zoneId_, *[ZoneCompletionType|#ZoneCompletionType]* _zoneCompletionType_, *luaindex* _zoneCompletionTypeIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The ID of the zone. |
| zoneCompletionType | [ZoneCompletionType|#ZoneCompletionType] | The type of zone completion. |
| zoneCompletionTypeIndex | luaindex | The index of the zone completion type. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| iconFile | textureName | The icon file path for the zone story activity. |

## Example

```lua
local icon = GetZoneStoryActivityIconForCompletionTypeAndIndex(zoneId, zoneCompletionType, zoneCompletionTypeIndex)

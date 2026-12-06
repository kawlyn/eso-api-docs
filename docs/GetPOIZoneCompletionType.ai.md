+++
title = "GetPOIZoneCompletionType"
api_version = "101051"
category = "General"
+++

# GetPOIZoneCompletionType

Returns the completion type of a specific point of interest within a zone.

## Signature

```lua
GetPOIZoneCompletionType(*luaindex* _zoneIndex_, *luaindex* _poiIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneIndex | luaindex | The index of the zone. |
| poiIndex | luaindex | The index of the point of interest. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneCompletionType | [ZoneCompletionType|#ZoneCompletionType] | The completion type of the point of interest. |

## Example

```lua
local zoneIndex = 1
local poiIndex = 1
local zoneCompletionType = GetPOIZoneCompletionType(zoneIndex, poiIndex)
if zoneCompletionType == ZONE_COMPLETION_TYPE_DELVES then
    print("This is a delve.")
end

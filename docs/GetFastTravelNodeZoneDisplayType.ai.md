+++
title = "GetFastTravelNodeZoneDisplayType"
api_version = "101051"
category = "General"
+++

# GetFastTravelNodeZoneDisplayType

Returns the display type of a fast travel node based on its index.

## Signature

```lua
GetFastTravelNodeZoneDisplayType(luaindex nodeIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| nodeIndex | luaindex | The index of the fast travel node. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneDisplayType | [ZoneDisplayType|#ZoneDisplayType] | The display type of the fast travel node. |

## Example

```lua
local nodeIndex = 1
local zoneDisplayType = GetFastTravelNodeZoneDisplayType(nodeIndex)
if zoneDisplayType == ZONE_DISPLAY_TYPE_ADVENTURE_ZONE then
    -- Handle adventure zone logic
end

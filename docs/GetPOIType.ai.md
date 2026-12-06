+++
title = "GetPOIType"
api_version = "101051"
category = "General"
+++

# GetPOIType

Returns the type of a specific point of interest within a zone.

## Signature

```lua
GetPOIType(luaindex zoneIndex, luaindex poiIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneIndex | luaindex | The index of the zone. |
| poiIndex | luaindex | The index of the point of interest. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| poiType | [PointOfInterestType|#PointOfInterestType] | The type of the point of interest. |

## Example

```lua
local poiType = GetPOIType(zoneIndex, poiIndex)
if poiType == POI_TYPE_WAYSHRINE then
    return true
end

+++
title = "GetPOIWorldEventInstanceId"
api_version = "101051"
category = "Group & Instance"
+++

# GetPOIWorldEventInstanceId

Retrieves the unique identifier for a world event associated with a specific point of interest on the map.

## Signature

```lua
GetPOIWorldEventInstanceId(luaindex zoneIndex, luaindex poiIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneIndex | luaindex | The index of the zone. |
| poiIndex | luaindex | The index of the point of interest. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| worldEventInstanceId | integer | The unique identifier for the world event. |

## Example

```lua
local worldEventInstanceId = GetPOIWorldEventInstanceId(zoneIndex, poiIndex)

if worldEventInstanceId ~= 0 then
    local worldEventTag = ZO_MapPin.CreateWorldEventPOIPinTag(worldEventInstanceId, zoneIndex, poiIndex)
end

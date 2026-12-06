+++
title = "GetWorldEventPOIInfo"
api_version = "101051"
category = "General"
+++

# GetWorldEventPOIInfo

Retrieves the zone and point of interest indices for a specific world event instance.

## Signature

```lua
GetWorldEventPOIInfo(*integer* _worldEventInstanceId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| worldEventInstanceId | integer | The ID of the world event instance. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneIndex | luaindex | The index of the zone. |
| poiIndex | luaindex | The index of the point of interest. |

## Example

```lua
local zoneIndex, poiIndex = GetWorldEventPOIInfo(worldEventInstanceId)

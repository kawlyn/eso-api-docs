+++
title = "GetPOIIndices"
api_version = "101051"
category = "General"
+++

# GetPOIIndices

Returns the zone index and poi index for a given activity ID.

## Signature

```lua
GetPOIIndices(*integer* _poiId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| poiId | integer | The activity ID. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneIndex | luaindex | The zone index of the POI. |
| poiIndex | luaindex | The poi index within the zone. |

## Example

```lua
local zoneIndex, poiIndex = GetPOIIndices(activityId)

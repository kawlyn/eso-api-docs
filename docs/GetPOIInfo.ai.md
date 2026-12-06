+++
title = "GetPOIInfo"
api_version = "101051"
category = "General"
+++

# GetPOIInfo

Retrieves information about a Point of Interest (POI) based on the zone and POI indices.

## Signature

```lua
GetPOIInfo(luaindex zoneIndex, luaindex poiIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneIndex | luaindex | The index of the zone containing the POI. |
| poiIndex | luaindex | The index of the specific POI. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| objectiveName | string | The name of the objective associated with the POI. |
| objectiveLevel | integer | The level of the objective. |
| startDescription | string | The description of the objective when it starts. |
| finishedDescription | string | The description of the objective when it is finished. |

## Example

```lua
local name, _, _, finishedDescription = GetPOIInfo(zoneIndex, poiIndex)

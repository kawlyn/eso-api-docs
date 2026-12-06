+++
title = "GetPOIInstanceType"
api_version = "101051"
category = "Group & Instance"
+++

# GetPOIInstanceType

Retrieves the instance type of a specific Point of Interest (POI) on the world map.

## Signature

```lua
GetPOIInstanceType(luaindex zoneIndex, luaindex poiIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneIndex | luaindex | The index of the zone. |
| poiIndex | luaindex | The index of the POI. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| instanceType | InstanceType | The type of instance. |

## Example

```lua
local instanceType = GetPOIInstanceType(zoneIndex, poiIndex)

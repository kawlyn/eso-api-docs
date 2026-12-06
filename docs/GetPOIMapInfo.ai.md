+++
title = "GetPOIMapInfo"
api_version = "101051"
category = "General"
+++

# GetPOIMapInfo

Returns information about a specific Point of Interest (POI) on the map, including its normalized coordinates, pin type, icon, and discovery status.

## Signature

```lua
GetPOIMapInfo(*luaindex* _zoneIndex_, *luaindex* _poiIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneIndex | luaindex | The index of the zone containing the POI. |
| poiIndex | luaindex | The index of the specific POI. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| normalizedX | number | The normalized X coordinate of the POI. |
| normalizedZ | number | The normalized Z coordinate of the POI. |
| poiPinType | [MapDisplayPinType|#MapDisplayPinType] | The type of pin representing the POI. |
| icon | textureName | The texture file path for the POI icon. |
| isShownInCurrentMap | bool | True if the POI is currently shown on the map. |
| linkedCollectibleIsLocked | bool | True if the linked collectible is locked. |
| isDiscovered | bool | True if the POI has been discovered. |
| isNearby | bool | True if the POI is nearby. |

## Example

```lua
local zoneIndex = 1
local poiIndex = 1
local _, _, _, _, isShownInCurrentMap, _, isDiscovered, _ = GetPOIMapInfo(zoneIndex, poiIndex)

if isShownInCurrentMap and isDiscovered then
    -- Logic to handle the POI
end

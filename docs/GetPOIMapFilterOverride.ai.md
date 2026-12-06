+++
title = "GetPOIMapFilterOverride"
api_version = "101051"
category = "General"
+++

# GetPOIMapFilterOverride

Retrieves the map filter override for a specific Point of Interest (POI) in a zone.

## Signature

```lua
GetPOIMapFilterOverride(luaindex zoneIndex, luaindex poiIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneIndex | luaindex | The index of the zone. |
| poiIndex | luaindex | The index of the POI. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| mapFilterOverride | [MapFilter] | The map filter override value. |

## Example

```lua
local mapFilterOverride = GetPOIMapFilterOverride(zoneIndex, poiIndex)
if mapFilterOverride ~= MAP_FILTER_NONE then
    if mapFilterOverride == MAP_FILTER_WAYSHRINES then
    end
end

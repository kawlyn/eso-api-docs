+++
title = "GetZoneSkyshardId"
api_version = "101051"
category = "General"
+++

# GetZoneSkyshardId

Retrieves the ID of a specific skyshard within a given zone based on its index.

## Signature

```lua
GetZoneSkyshardId(*integer* _zoneId_, *luaindex* _skyshardIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The ID of the zone containing the skyshard. |
| skyshardIndex | luaindex | The index of the skyshard within the zone. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| skyshardId | integer | The ID of the skyshard. |

## Example

```lua
local zoneId = ZO_ExplorationUtils_GetZoneStoryZoneIdForCurrentMap()
local numSkyshardsInZone = GetNumSkyshardsInZone(zoneId)
for skyshardIndex = 1, numSkyshardsInZone do
    local skyshardId = GetZoneSkyshardId(zoneId, skyshardIndex)
end

+++
title = "GetCollectibleIdForZone"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleIdForZone

Returns the collectible ID associated with the specified zone index.

## Signature

```lua
GetCollectibleIdForZone(luaindex zoneIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneIndex | luaindex | The index of the zone. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible associated with the zone. |

## Example

```lua
local zoneIndex = GetZoneIndex(WESTERN_SKYRIM_ZONE_ID)
local collectibleId = GetCollectibleIdForZone(zoneIndex)

+++
title = "IsZoneCollectibleLocked"
api_version = "101051"
category = "Collectibles"
+++

# IsZoneCollectibleLocked

Checks whether the collectibles for a specific zone are locked.

## Signature

```lua
IsZoneCollectibleLocked(*luaindex* _zoneIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneIndex | luaindex | The index of the zone. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isZoneCollectibleLocked | bool | True if the zone's collectibles are locked, false otherwise. |

## Example

```lua
local zoneIndex = GetZoneIndex(1)
local isLocked = IsZoneCollectibleLocked(zoneIndex)
if isLocked then
    -- Handle locked state
end

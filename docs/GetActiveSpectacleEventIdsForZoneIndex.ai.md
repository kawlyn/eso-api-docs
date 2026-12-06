+++
title = "GetActiveSpectacleEventIdsForZoneIndex"
api_version = "101051"
category = "General"
+++

# GetActiveSpectacleEventIdsForZoneIndex

Returns the spectacle event ID for the specified zone index.

## Signature

```lua
GetActiveSpectacleEventIdsForZoneIndex(*luaindex* _zoneIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneIndex | luaindex | The index of the zone. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| activeSpectacleEventId | integer | The spectacle event ID. |

## Example

```lua
local zoneIndex = GetCurrentMapZoneIndex()
local spectacleId = GetActiveSpectacleEventIdsForZoneIndex(zoneIndex)
if spectacleId == nil then
    return
end

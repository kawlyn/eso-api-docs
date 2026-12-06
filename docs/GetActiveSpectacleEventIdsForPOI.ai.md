+++
title = "GetActiveSpectacleEventIdsForPOI"
api_version = "101051"
category = "General"
+++

# GetActiveSpectacleEventIdsForPOI

Returns a numerically indexed table of the active spectacle event ids associated with the specified zone index and poi index, or nil if there are no associated active spectacle events.

## Signature

```lua
GetActiveSpectacleEventIdsForPOI(luaindex zoneIndex, luaindex poiIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneIndex | luaindex | The index of the zone. |
| poiIndex | luaindex | The index of the point of interest. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| activeSpectacleEventId | integer | A numerically indexed table of active spectacle event ids, or nil if there are no associated active spectacle events. |

## Example

```lua
local activeSpectacleEventIds = { GetActiveSpectacleEventIdsForPOI(zoneIndex, poiIndex) }
if #activeSpectacleEventIds > 0 then
    return activeSpectacleEventIds
end
return nil

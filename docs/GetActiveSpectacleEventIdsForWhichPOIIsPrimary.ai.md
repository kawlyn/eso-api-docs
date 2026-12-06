+++
title = "GetActiveSpectacleEventIdsForWhichPOIIsPrimary"
api_version = "101051"
category = "General"
+++

# GetActiveSpectacleEventIdsForWhichPOIIsPrimary

Returns the ID of the primary spectacle event for a specific POI index within a zone.

## Signature

```lua
GetActiveSpectacleEventIdsForWhichPOIIsPrimary(luaindex zoneIndex, luaindex poiIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneIndex | luaindex | The index of the zone. |
| poiIndex | luaindex | The index of the POI. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| primaryActiveSpectacleEventId | integer | The ID of the primary spectacle event. |

## Example

```lua
local zoneIndex = 1
local poiIndex = 1
local firstPrimarySpectacleEvent = GetActiveSpectacleEventIdsForWhichPOIIsPrimary(zoneIndex, poiIndex)

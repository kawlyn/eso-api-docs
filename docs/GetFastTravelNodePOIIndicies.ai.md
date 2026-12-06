+++
title = "GetFastTravelNodePOIIndicies"
api_version = "101051"
category = "General"
+++

# GetFastTravelNodePOIIndicies

Retrieves the zone and point-of-interest indices associated with a specific fast travel node index.

## Signature

```lua
GetFastTravelNodePOIIndicies(luaindex nodeIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| nodeIndex | luaindex | The index of the fast travel node. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneIndex | luaindex | The index of the zone associated with the fast travel node. |
| poiIndex | luaindex | The index of the point of interest associated with the fast travel node. |

## Example

```lua
local nodeIndex = pin:GetFastTravelNodeIndex()
local zoneIndex, poiIndex = GetFastTravelNodePOIIndicies(nodeIndex)
local poiStartDesc, poiFinishedDesc = select(3, GetPOIInfo(zoneIndex, poiIndex))

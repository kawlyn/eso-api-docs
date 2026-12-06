+++
title = "GetKeepTravelNetworkNodePosition"
api_version = "101051"
category = "General"
+++

# GetKeepTravelNetworkNodePosition

Returns the normalized X and Y coordinates of a keep travel network node.

## Signature

```lua
GetKeepTravelNetworkNodePosition(luaindex nodeIndex, BattlegroundQueryContextType bgContext)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| nodeIndex | luaindex | Index of the keep travel network node. |
| bgContext | BattlegroundQueryContextType | Context type for battleground queries. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| normalizedX | number | Normalized X coordinate of the node. |
| normalizedY | number | Normalized Y coordinate of the node. |

## Example

```lua
local normalizedX, normalizedY = GetKeepTravelNetworkNodePosition(keepIndex, bgContext)
if ZO_WorldMap_IsNormalizedPointInsideMapBounds(normalizedX, normalizedY) then
    -- Logic to handle keep position
end

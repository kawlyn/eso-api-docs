+++
title = "GetKeepTravelNetworkNodeInfo"
api_version = "101051"
category = "General"
+++

# GetKeepTravelNetworkNodeInfo

Returns information about a keep travel network node, including its ID, accessibility status, and normalized coordinates.

## Signature

```lua
GetKeepTravelNetworkNodeInfo(luaindex nodeIndex, [BattlegroundQueryContextType|#BattlegroundQueryContextType] bgContext)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| nodeIndex | luaindex | The index of the keep travel network node. |
| bgContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for the battleground query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |
| accessible | bool | True if the keep is accessible. |
| normalizedX | number | The normalized X coordinate of the keep. |
| normalizedY | number | The normalized Y coordinate of the keep. |

## Example

```lua
local bgContext = ZO_WorldMap_GetBattlegroundQueryType()
for i = 1, GetNumKeepTravelNetworkNodes(bgContext) do
    local keepId, accessible, normalizedX, normalizedY = GetKeepTravelNetworkNodeInfo(i, bgContext)
end

+++
title = "GetNumKeepTravelNetworkNodes"
api_version = "101051"
category = "General"
+++

# GetNumKeepTravelNetworkNodes

Returns the number of keep travel network nodes for a specific battleground context.

## Signature

```lua
GetNumKeepTravelNetworkNodes(*[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _bgContext_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bgContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for the battleground query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numNodes | integer | The number of keep travel network nodes. |

## Example

```lua
local bgContext = ZO_WorldMap_GetBattlegroundQueryType();
local count = GetNumKeepTravelNetworkNodes(bgContext);

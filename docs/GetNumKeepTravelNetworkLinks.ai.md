+++
title = "GetNumKeepTravelNetworkLinks"
api_version = "101051"
category = "General"
+++

# GetNumKeepTravelNetworkLinks

Returns the number of keep travel network links for the specified battleground query context.

## Signature

```lua
GetNumKeepTravelNetworkLinks(*[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _bgContext_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bgContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The battleground query context type to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numLinks | integer | The number of keep travel network links. |

## Example

```lua
local bgContext = ZO_WorldMap_GetBattlegroundQueryType()
local numLinks = GetNumKeepTravelNetworkLinks(bgContext)

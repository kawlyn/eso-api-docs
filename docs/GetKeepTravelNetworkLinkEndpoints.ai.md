+++
title = "GetKeepTravelNetworkLinkEndpoints"
api_version = "101051"
category = "General"
+++

# GetKeepTravelNetworkLinkEndpoints

Returns the indices of the two keeps connected by a specific travel network link.

## Signature

```lua
GetKeepTravelNetworkLinkEndpoints(luaindex linkIndex, [BattlegroundQueryContextType|#BattlegroundQueryContextType] bgContext)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| linkIndex | luaindex | The index of the travel network link. |
| bgContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for the query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| keepAIndex | luaindex | The index of the first keep. |
| keepBIndex | luaindex | The index of the second keep. |

## Example

No examples found in call sites.

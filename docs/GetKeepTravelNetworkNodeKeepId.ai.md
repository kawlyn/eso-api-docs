+++
title = "GetKeepTravelNetworkNodeKeepId"
api_version = "101051"
category = "General"
+++

# GetKeepTravelNetworkNodeKeepId

Retrieves the keep ID for a specific keep travel network node index and background context.

## Signature

```lua
GetKeepTravelNetworkNodeKeepId(luaindex nodeIndex, [BattlegroundQueryContextType|#BattlegroundQueryContextType] bgContext)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| nodeIndex | luaindex | The index of the keep travel network node. |
| bgContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for battleground queries. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |

## Example

```lua
local keepId = GetKeepTravelNetworkNodeKeepId(keepIndex, bgContext)

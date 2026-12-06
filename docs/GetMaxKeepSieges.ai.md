+++
title = "GetMaxKeepSieges"
api_version = "101051"
category = "General"
+++

# GetMaxKeepSieges

Returns the maximum number of siege weapons allowed at a specific keep.

## Signature

```lua
GetMaxKeepSieges(*integer* _keepId_, *[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _battlegroundContext_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |
| battlegroundContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for the query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| maxSiege | integer | The maximum number of siege weapons allowed at the keep. |

## Example

```lua
local maxSiegeWeapons = GetMaxKeepSieges(keepId, battlegroundContext)

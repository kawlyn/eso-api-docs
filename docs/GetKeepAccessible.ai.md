+++
title = "GetKeepAccessible"
api_version = "101051"
category = "General"
+++

# GetKeepAccessible

Checks if a keep is accessible based on the provided keep ID and battleground query context.

## Signature

```lua
GetKeepAccessible(*integer* _keepId_, *[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _bgContext_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep to check. |
| bgContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for the battleground query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| accessible | bool | True if the keep is accessible, false otherwise. |

## Example

```lua
local bgContext = ZO_WorldMap_GetBattlegroundQueryType()
if GetKeepAccessible(keepId, bgContext) then
    -- Keep is accessible
end

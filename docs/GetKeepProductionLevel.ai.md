+++
title = "GetKeepProductionLevel"
api_version = "101051"
category = "General"
+++

# GetKeepProductionLevel

Returns the production level of a keep based on the specified context and upgrade level limit.

## Signature

```lua
GetKeepProductionLevel(integer keepId, BattlegroundQueryContextType battlegroundContext, bool limitToHighestUpgradeLevel)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |
| battlegroundContext | BattlegroundQueryContextType | The context type for the battleground query. |
| limitToHighestUpgradeLevel | bool | Whether to limit the result to the highest upgrade level. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| productionLevel | integer | The production level of the keep. |

## Example

```lua
local level = GetKeepProductionLevel(keepId, BATTLEGROUND_QUERY_CONTEXT_DEFAULT, true)

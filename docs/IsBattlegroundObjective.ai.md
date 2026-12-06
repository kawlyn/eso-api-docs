+++
title = "IsBattlegroundObjective"
api_version = "101051"
category = "General"
+++

# IsBattlegroundObjective

Checks if a specific objective is part of a battleground.

## Signature

```lua
IsBattlegroundObjective(integer keepId, integer objectiveId, BattlegroundQueryContextType battlegroundContext)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |
| objectiveId | integer | The ID of the objective. |
| battlegroundContext | BattlegroundQueryContextType | The context type for the battleground query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isInBattleground | bool | True if the objective is a battleground objective, false otherwise. |

## Example

```lua
local keepId = 123
local objectiveId = 456
local battlegroundContext = BGQUERY_LOCAL
if IsBattlegroundObjective(keepId, objectiveId, battlegroundContext) then
    -- Logic to handle battleground objective
end

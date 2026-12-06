+++
title = "GetObjectiveIdsForIndex"
api_version = "101051"
category = "General"
+++

# GetObjectiveIdsForIndex

Retrieves the keep ID, objective ID, and battleground context for a specific objective index.

## Signature

```lua
GetObjectiveIdsForIndex(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the objective. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep associated with the objective. |
| objectiveId | integer | The ID of the objective. |
| battlegroundContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for the battleground objective. |

## Example

```lua
for i = 1, GetNumObjectives() do
    local keepId, objectiveId, battlegroundContext = GetObjectiveIdsForIndex(i)
    if IsBattlegroundObjective(keepId, objectiveId, battlegroundContext) then
        -- Process objective data
    end
end

+++
title = "DoesObjectiveExist"
api_version = "101051"
category = "General"
+++

# DoesObjectiveExist

Checks if a specific objective exists for a keep in the current battleground context.

## Signature

```lua
DoesObjectiveExist(integer keepId, integer objectiveId, [BattlegroundQueryContextType|#BattlegroundQueryContextType] battlegroundContext)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |
| objectiveId | integer | The ID of the objective. |
| battlegroundContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for the battleground query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| exists | bool | True if the objective exists, false otherwise. |

## Example

```lua
if DoesObjectiveExist(self:GetObjectiveIds()) then
    -- Logic to handle the existing objective
end

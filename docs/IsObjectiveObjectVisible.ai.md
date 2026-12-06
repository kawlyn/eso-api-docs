+++
title = "IsObjectiveObjectVisible"
api_version = "101051"
category = "General"
+++

# IsObjectiveObjectVisible

Checks whether a specific objective object is currently visible.

## Signature

```lua
IsObjectiveObjectVisible(integer keepId, integer objectiveId, [BattlegroundQueryContextType|#BattlegroundQueryContextType] battlegroundContext)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep associated with the objective. |
| objectiveId | integer | The ID of the objective. |
| battlegroundContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for the battleground query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isVisible | bool | True if the objective object is visible, otherwise false. |

## Example

```lua
local isVisible = IsObjectiveObjectVisible(keepId, objectiveId, bgContext)

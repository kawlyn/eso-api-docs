+++
title = "GetKeepThatHasCapturedThisArtifactScrollObjective"
api_version = "101051"
category = "General"
+++

# GetKeepThatHasCapturedThisArtifactScrollObjective

Returns the ID of the keep that captured the specified objective.

## Signature

```lua
GetKeepThatHasCapturedThisArtifactScrollObjective(integer keepId, integer objectiveId, BattlegroundQueryContextType battlegroundContext)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep to check. |
| objectiveId | integer | The ID of the objective to check. |
| battlegroundContext | BattlegroundQueryContextType | The context type for the query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| capturedAtKeepId | integer | The ID of the keep that captured the objective, or 0 if none. |

## Example

No examples found in call sites.

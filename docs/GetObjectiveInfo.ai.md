+++
title = "GetObjectiveInfo"
api_version = "101051"
category = "General"
+++

# GetObjectiveInfo

Retrieves the name, type, and state of a specific objective associated with a keep.

## Signature

```lua
GetObjectiveInfo(integer keepId, integer objectiveId, BattlegroundQueryContextType battlegroundContext)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |
| objectiveId | integer | The ID of the objective. |
| battlegroundContext | [BattlegroundQueryContextType](#BattlegroundQueryContextType) | The context type for battleground objectives. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| objectiveName | string | The name of the objective. |
| objectiveType | [ObjectiveType](#ObjectiveType) | The type of the objective. |
| objectiveState | [ObjectiveControlState](#ObjectiveControlState) | The current state of the objective. |

## Example

```lua
local _, artifactType, artifactState = GetObjectiveInfo(keepId, objectiveId, battlegroundContext)

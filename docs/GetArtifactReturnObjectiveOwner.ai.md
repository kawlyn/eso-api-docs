+++
title = "GetArtifactReturnObjectiveOwner"
api_version = "101051"
category = "General"
+++

# GetArtifactReturnObjectiveOwner

Returns the alliance of the owner for a specific artifact return objective within a keep.

## Signature

```lua
GetArtifactReturnObjectiveOwner(*integer* _keepId_, *integer* _objectiveId_, *[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _battlegroundContext_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep containing the objective. |
| objectiveId | integer | The ID of the artifact return objective. |
| battlegroundContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for the battleground query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| ownerAlliance | [Alliance|#Alliance] | The alliance that owns the objective. |

## Example

No examples found in call sites.

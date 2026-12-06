+++
title = "GetObjectiveControlState"
api_version = "101051"
category = "General"
+++

# GetObjectiveControlState

Returns the control state of a specific objective within a keep, considering the specified battleground context.

## Signature

```lua
GetObjectiveControlState(*integer* _keepId_, *integer* _objectiveId_, *[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _battlegroundContext_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep containing the objective. |
| objectiveId | integer | The ID of the objective within the keep. |
| battlegroundContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for the battleground query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| controlState | [ObjectiveControlState|#ObjectiveControlState] | The current control state of the objective. |

## Example

No examples found in call sites.

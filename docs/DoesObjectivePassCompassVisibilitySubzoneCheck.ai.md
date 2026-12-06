+++
title = "DoesObjectivePassCompassVisibilitySubzoneCheck"
api_version = "101051"
category = "General"
+++

# DoesObjectivePassCompassVisibilitySubzoneCheck

Checks if an objective passes the compass visibility subzone check for a specific keep and objective.

## Signature

```lua
DoesObjectivePassCompassVisibilitySubzoneCheck(*integer* _keepId_, *integer* _objectiveId_, *[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _battlegroundContext_)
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
| doesPassVisiblityCheck | bool | Indicates whether the objective passes the visibility check. |

## Example

No examples found in call sites.

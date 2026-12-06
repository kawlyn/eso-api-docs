+++
title = "IsCaptureAreaObjectiveCaptured"
api_version = "101051"
category = "General"
+++

# IsCaptureAreaObjectiveCaptured

Checks whether a specific objective within a capture area is currently captured.

## Signature

```lua
IsCaptureAreaObjectiveCaptured(*integer* _keepId_, *integer* _objectiveId_, *[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _battlegroundContext_)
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
| isCaptured | bool | True if the objective is captured, false otherwise. |

## Example

No examples found in call sites.

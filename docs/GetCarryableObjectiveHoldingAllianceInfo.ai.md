+++
title = "GetCarryableObjectiveHoldingAllianceInfo"
api_version = "101051"
category = "General"
+++

# GetCarryableObjectiveHoldingAllianceInfo

Returns the current and last alliance holding a specific objective within a keep.

## Signature

```lua
GetCarryableObjectiveHoldingAllianceInfo(*integer* _keepId_, *integer* _objectiveId_, *[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _battlegroundContext_)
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
| holdingAlliance | [Alliance|#Alliance] | The alliance currently holding the objective. |
| lastHoldingAlliance | [Alliance|#Alliance] | The alliance that last held the objective. |

## Example

No examples found in call sites.

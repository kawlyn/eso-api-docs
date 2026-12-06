+++
title = "GetCaptureAreaObjectiveLastInfluenceState"
api_version = "101051"
category = "General"
+++

# GetCaptureAreaObjectiveLastInfluenceState

Returns the last alliance and influence source range status for a capture area objective associated with a keep.

## Signature

```lua
GetCaptureAreaObjectiveLastInfluenceState(*integer* _keepId_, *integer* _objectiveId_, *[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _battlegroundContext_)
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
| alliance | [Alliance|#Alliance] | The alliance that last influenced the capture area. |
| wereInfluenceSourcesInRangeOfCaptureArea | bool | Whether influence sources were in range of the capture area. |

## Example

No examples found in call sites.

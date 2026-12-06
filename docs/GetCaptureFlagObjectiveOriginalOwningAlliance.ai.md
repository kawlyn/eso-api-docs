+++
title = "GetCaptureFlagObjectiveOriginalOwningAlliance"
api_version = "101051"
category = "General"
+++

# GetCaptureFlagObjectiveOriginalOwningAlliance

Returns the alliance that originally owned the capture flag objective for a keep.

## Signature

```lua
GetCaptureFlagObjectiveOriginalOwningAlliance(integer keepId, integer objectiveId, BattlegroundQueryContextType battlegroundContext)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | Keep ID of the keep. |
| objectiveId | integer | Objective ID of the capture flag. |
| battlegroundContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | Context type for the query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| originalOwningAlliance | [Alliance|#Alliance] | The alliance that originally owned the objective. |

## Example

No examples found in call sites.

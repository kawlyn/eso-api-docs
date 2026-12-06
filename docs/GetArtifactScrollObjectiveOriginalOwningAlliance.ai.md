+++
title = "GetArtifactScrollObjectiveOriginalOwningAlliance"
api_version = "101051"
category = "General"
+++

# GetArtifactScrollObjectiveOriginalOwningAlliance

Returns the alliance that originally owned the specified objective on the given keep.

## Signature

```lua
GetArtifactScrollObjectiveOriginalOwningAlliance(*integer* _keepId_, *integer* _objectiveId_, *[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _battlegroundContext_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |
| objectiveId | integer | The ID of the objective. |
| battlegroundContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for battleground queries. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| originalOwningAlliance | [Alliance|#Alliance] | The alliance that originally owned the objective. |

## Example

No examples found in call sites.

+++
title = "GetReturnObjectiveOwner"
api_version = "101051"
category = "General"
+++

# GetReturnObjectiveOwner

Returns the alliance that owns a specific objective within a keep.

## Signature

```lua
GetReturnObjectiveOwner(integer keepId, integer objectiveId, [BattlegroundQueryContextType|#BattlegroundQueryContextType] battlegroundContext)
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
| ownerAlliance | [Alliance|#Alliance] | The alliance that owns the objective. |

## Example

No examples found in call sites.

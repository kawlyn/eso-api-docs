+++
title = "GetCaptureAreaObjectiveOwner"
api_version = "101051"
category = "General"
+++

# GetCaptureAreaObjectiveOwner

Returns the alliance that currently owns a specific objective within a keep capture area.

## Signature

```lua
GetCaptureAreaObjectiveOwner(integer keepId, integer objectiveId, BattlegroundQueryContextType battlegroundContext)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | Identifies the keep. |
| objectiveId | integer | Identifies the objective. |
| battlegroundContext | BattlegroundQueryContextType | Specifies the context for the query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| ownerAlliance | Alliance | Returns the alliance that owns the objective. |

## Example

No examples found in call sites.

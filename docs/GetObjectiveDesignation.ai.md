+++
title = "GetObjectiveDesignation"
api_version = "101051"
category = "General"
+++

# GetObjectiveDesignation

Retrieves the designation of a specific objective within a keep, considering a specific battleground context.

## Signature

```lua
GetObjectiveDesignation(integer keepId, integer objectiveId, BattlegroundQueryContextType battlegroundContext)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep the objective belongs to. |
| objectiveId | integer | The ID of the objective. |
| battlegroundContext | BattlegroundQueryContextType | The context type for the battleground query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| designation | ObjectiveDesignation | The designation of the objective. |

## Example

```lua
self.designation = GetObjectiveDesignation(keepId, objectiveId, battlegroundContext)

+++
title = "GetObjectiveType"
api_version = "101051"
category = "General"
+++

# GetObjectiveType

Returns the type of an objective for a keep in a battleground context.

## Signature

```lua
GetObjectiveType(integer keepId, integer objectiveId, BattlegroundQueryContextType battlegroundContext)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | None |
| objectiveId | integer | None |
| battlegroundContext | BattlegroundQueryContextType | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| objectiveType | ObjectiveType | None |

## Example

```lua
if GetObjectiveType(keepId, objectiveId, battlegroundContext) == OBJECTIVE_CAPTURE_AREA then
    -- Logic for capture area objective
end

+++
title = "GetObjectiveVirtualId"
api_version = "101051"
category = "General"
+++

# GetObjectiveVirtualId

Returns the virtual ID for a specific objective within a keep.

## Signature

```lua
GetObjectiveVirtualId(integer keepId, integer objectiveId, [BattlegroundQueryContextType|#BattlegroundQueryContextType] battlegroundContext)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | None |
| objectiveId | integer | None |
| battlegroundContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| virtualId | integer | None |

## Example

```lua
return GetObjectiveVirtualId(self:GetObjectiveIds())

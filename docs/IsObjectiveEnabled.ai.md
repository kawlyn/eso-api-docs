+++
title = "IsObjectiveEnabled"
api_version = "101051"
category = "General"
+++

# IsObjectiveEnabled

Checks if a specific objective is enabled.

## Signature

```lua
IsObjectiveEnabled(*integer* _keepId_, *integer* _objectiveId_, *[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _battlegroundContext_)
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
| isEnabled | bool | None |

## Example

```lua
local keepId = 1
local objectiveId = 2
local bgContext = BATTLEGROUND_QUERY_CONTEXT_DEFAULT
local isEnabled = IsObjectiveEnabled(keepId, objectiveId, bgContext)

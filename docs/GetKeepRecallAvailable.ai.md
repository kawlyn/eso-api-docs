+++
title = "GetKeepRecallAvailable"
api_version = "101051"
category = "General"
+++

# GetKeepRecallAvailable

Checks if a specific keep allows a player to use a recall stone.

## Signature

```lua
GetKeepRecallAvailable(*integer* _keepId_, *[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _battlegroundContext_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep to check. |
| battlegroundContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for battleground queries. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canRecall | bool | True if a recall is available for the keep, false otherwise. |

## Example

```lua
local keepId = 12345
local bgContext = ZO_BattlegroundQueryContextType.All
local canRecall = GetKeepRecallAvailable(keepId, bgContext)
if canRecall then
    -- Logic to handle available recall
end

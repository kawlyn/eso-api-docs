+++
title = "GetCurrentBattlegroundRoundResult"
api_version = "101051"
category = "General"
+++

# GetCurrentBattlegroundRoundResult

Returns the result of a specific battleground round.

## Signature

```lua
GetCurrentBattlegroundRoundResult(luaindex:nilable roundIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| roundIndex | luaindex:nilable | The index of the round to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| roundResult | [BattlegroundRoundResult|#BattlegroundRoundResult]:nilable | The result of the specified round. |

## Example

```lua
local roundResult = GetCurrentBattlegroundRoundResult(roundIndex)

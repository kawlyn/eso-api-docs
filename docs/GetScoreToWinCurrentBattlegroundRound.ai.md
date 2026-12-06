+++
title = "GetScoreToWinCurrentBattlegroundRound"
api_version = "101051"
category = "General"
+++

# GetScoreToWinCurrentBattlegroundRound

Returns the score required to win the current battleground round.

## Signature

```lua
GetScoreToWinCurrentBattlegroundRound(luaindex:nilable roundIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| roundIndex | luaindex:nilable | The index of the round to check, or nil for the current round. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | integer | The score required to win the specified round. |

## Example

```lua
local scoreToWin = GetScoreToWinCurrentBattlegroundRound()

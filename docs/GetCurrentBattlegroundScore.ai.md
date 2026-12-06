+++
title = "GetCurrentBattlegroundScore"
api_version = "101051"
category = "General"
+++

# GetCurrentBattlegroundScore

Retrieves the score for a specific team in a specific round of a battleground.

## Signature

```lua
GetCurrentBattlegroundScore(luaindex roundIndex, [BattlegroundTeam|#BattlegroundTeam] team)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| roundIndex | luaindex | The index of the battleground round. |
| team | [BattlegroundTeam|#BattlegroundTeam] | The team to get the score for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| score | integer | The score of the specified team. |

## Example

```lua
local roundIndex = GetCurrentBattlegroundRoundIndex()
local team = TEAM_TYPE_BATTLEGROUND
local score = GetCurrentBattlegroundScore(roundIndex, team)

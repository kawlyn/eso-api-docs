+++
title = "GetCurrentBattlegroundRoundsWonByTeam"
api_version = "101051"
category = "General"
+++

# GetCurrentBattlegroundRoundsWonByTeam

Returns the number of rounds won by the specified battleground team.

## Signature

```lua
GetCurrentBattlegroundRoundsWonByTeam(*[BattlegroundTeam|#BattlegroundTeam]* _battlegroundTeam_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| battlegroundTeam | [BattlegroundTeam|#BattlegroundTeam] | The team to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numWins | integer | The number of rounds won by the specified team. |

## Example

```lua
local teamIndex = 1
local roundsWon = GetCurrentBattlegroundRoundsWonByTeam(teamIndex)
print("Rounds won: " .. roundsWon)

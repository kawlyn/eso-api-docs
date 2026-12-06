+++
title = "DidCurrentBattlegroundTeamWinOrTieRound"
api_version = "101051"
category = "General"
+++

# DidCurrentBattlegroundTeamWinOrTieRound

Checks if a specified battleground team won or tied a specific round.

## Signature

```lua
DidCurrentBattlegroundTeamWinOrTieRound(battlegroundTeam, roundIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| battlegroundTeam | BattlegroundTeam | The team to evaluate. |
| roundIndex | luaindex:nilable | The round to evaluate. If omitted, evaluates the current round. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| wonOrTied | bool | True if the team won or tied the round, false otherwise. |

## Example

```lua
local roundIndex = BATTLEGROUND_SCOREBOARD_FRAGMENT:GetViewedRound()
local teamWon = DidCurrentBattlegroundTeamWinOrTieRound(self.battlegroundTeam, roundIndex)
if teamWon then
    scoreColor = ZO_BATTLEGROUND_WINNER_TEXT
end

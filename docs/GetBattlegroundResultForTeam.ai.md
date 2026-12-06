+++
title = "GetBattlegroundResultForTeam"
api_version = "101051"
category = "General"
+++

# GetBattlegroundResultForTeam

Returns the result of a battleground match for a specific team.

## Signature

```lua
GetBattlegroundResultForTeam(*[BattlegroundTeam|#BattlegroundTeam]* _battlegroundTeam_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| battlegroundTeam | BattlegroundTeam | The team to check the result for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | BattlegroundResult | The result of the match for the specified team. |

## Example

```lua
local playerTeam = GetUnitBattlegroundTeam("player")
local playerTeamBattlegroundResult = GetBattlegroundResultForTeam(playerTeam)

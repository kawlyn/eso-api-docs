+++
title = "GetBattlegroundTeamName"
api_version = "101051"
category = "General"
+++

# GetBattlegroundTeamName

Returns the name of a specific battleground team based on the provided team identifier.

## Signature

```lua
GetBattlegroundTeamName(*[BattlegroundTeam|#BattlegroundTeam]* _battlegroundTeam_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| battlegroundTeam | BattlegroundTeam | The specific battleground team to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the specified battleground team. |

## Example

```lua
local teamName = GetBattlegroundTeamName(battlegroundTeam)

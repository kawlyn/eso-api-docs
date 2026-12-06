+++
title = "DoesBattlegroundHaveTeam"
api_version = "101051"
category = "General"
+++

# DoesBattlegroundHaveTeam

Checks if a specific team exists within a given battleground.

## Signature

```lua
DoesBattlegroundHaveTeam(*integer* _battlegroundId_, *[BattlegroundTeam|#BattlegroundTeam]* _battlegroundTeam_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| battlegroundId | integer | The ID of the battleground to check. |
| battlegroundTeam | [BattlegroundTeam|#BattlegroundTeam] | The team ID to check for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasTeam | bool | True if the team exists in the battleground, false otherwise. |

## Example

```lua
if DoesBattlegroundHaveTeam(currentBattlegroundId, teamId) then
    -- Logic to handle the team
end

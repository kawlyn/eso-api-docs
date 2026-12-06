+++
title = "GetBattlegroundTeamByIndex"
api_version = "101051"
category = "General"
+++

# GetBattlegroundTeamByIndex

Retrieves a specific team object from a battleground by its index.

## Signature

```lua
GetBattlegroundTeamByIndex(*integer* _battlegroundId_, *luaindex* _teamIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| battlegroundId | integer | The ID of the battleground. |
| teamIndex | luaindex | The index of the team to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| battlegroundTeam | [BattlegroundTeam|#BattlegroundTeam]:nilable | The team object at the specified index, or nil if the index is invalid. |

## Example

```lua
local team = GetBattlegroundTeamByIndex(battlegroundId, 1)

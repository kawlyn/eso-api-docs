+++
title = "GetBattlegroundLeaderboardEntryInfo"
api_version = "101051"
category = "General"
+++

# GetBattlegroundLeaderboardEntryInfo

Retrieves information for a specific entry in a battleground leaderboard.

## Signature

```lua
GetBattlegroundLeaderboardEntryInfo(*[BattlegroundLeaderboardType|#BattlegroundLeaderboardType]* _battlegroundLeaderboardType_, *luaindex* _entryIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| battlegroundLeaderboardType | [BattlegroundLeaderboardType|#BattlegroundLeaderboardType] | The type of battleground leaderboard to query. |
| entryIndex | luaindex | The index of the entry to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rank | integer | The rank of the entry. |
| displayName | string | The display name of the entry. |
| characterName | string | The character name of the entry. |
| score | integer | The score of the entry. |

## Example

```lua
local function GetSingleBattlegroundEntryInfo(entryIndex, battlegroundLeaderboardType)
    return GetBattlegroundLeaderboardEntryInfo(battlegroundLeaderboardType, entryIndex)
end

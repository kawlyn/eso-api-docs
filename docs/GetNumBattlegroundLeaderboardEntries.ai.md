+++
title = "GetNumBattlegroundLeaderboardEntries"
api_version = "101051"
category = "General"
+++

# GetNumBattlegroundLeaderboardEntries

Returns the number of entries for a specific battleground leaderboard type.

## Signature

```lua
GetNumBattlegroundLeaderboardEntries(*[BattlegroundLeaderboardType|#BattlegroundLeaderboardType]* _battlegroundLeaderboardType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| battlegroundLeaderboardType | [BattlegroundLeaderboardType|#BattlegroundLeaderboardType] | The type of battleground leaderboard to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numLeaderboardEntries | integer | The number of entries for the specified leaderboard type. |

## Example

```lua
local count = GetNumBattlegroundLeaderboardEntries(BATTLEGROUND_LEADERBOARD_TYPE_DOMINION)

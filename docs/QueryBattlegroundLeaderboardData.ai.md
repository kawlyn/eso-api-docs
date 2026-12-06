+++
title = "QueryBattlegroundLeaderboardData"
api_version = "101051"
category = "General"
+++

# QueryBattlegroundLeaderboardData

Queries leaderboard data for a specific battleground type and returns the ready state of the data.

## Signature

```lua
QueryBattlegroundLeaderboardData(*[BattlegroundLeaderboardType|#BattlegroundLeaderboardType]* _battlegroundType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| battlegroundType | [BattlegroundLeaderboardType|#BattlegroundLeaderboardType] | The type of battleground to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| readyState | [LeaderboardDataReadyState|#LeaderboardDataReadyState] | The ready state of the queried data. |

## Example

```lua
local readyState = QueryBattlegroundLeaderboardData(LEADERBOARD_DATA_TYPE.BATTLEGROUND)

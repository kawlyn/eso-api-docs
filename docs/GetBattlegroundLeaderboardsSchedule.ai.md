+++
title = "GetBattlegroundLeaderboardsSchedule"
api_version = "101051"
category = "General"
+++

# GetBattlegroundLeaderboardsSchedule

Returns the time remaining until the current leaderboard period ends and the time until the next period starts for the specified leaderboard type.

## Signature

```lua
GetBattlegroundLeaderboardsSchedule([BattlegroundLeaderboardType|#BattlegroundLeaderboardType] leaderboardType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| leaderboardType | [BattlegroundLeaderboardType|#BattlegroundLeaderboardType] | The type of leaderboard to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| secondsUntilEnd | integer | The number of seconds remaining until the current period ends. |
| secondsUntilNextStart | integer | The number of seconds until the next period starts. |

## Example

```lua
local secsUntilEnd, secsUntilNextStart = GetBattlegroundLeaderboardsSchedule(self.selectedSubType)

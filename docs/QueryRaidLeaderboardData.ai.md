+++
title = "QueryRaidLeaderboardData"
api_version = "101051"
category = "General"
+++

# QueryRaidLeaderboardData

Queries the raid leaderboard data for a specific raid category and ID, returning the ready state of the data.

## Signature

```lua
QueryRaidLeaderboardData(*[RaidCategory|#RaidCategory]* _raidCategory_, *integer* _raidId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| raidCategory | [RaidCategory|#RaidCategory] | The category of the raid leaderboard to query. |
| raidId | integer | The ID of the specific raid to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| readyState | [LeaderboardDataReadyState|#LeaderboardDataReadyState] | The ready state of the queried raid leaderboard data. |

## Example

```lua
local readyState = QueryRaidLeaderboardData(raidCategory, raidId)
if readyState == LEADERBOARD_DATA_READY then
    self:OnRaidLeaderboardDataReceived(raidCategory, raidId)
end

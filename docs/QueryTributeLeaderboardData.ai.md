+++
title = "QueryTributeLeaderboardData"
api_version = "101051"
category = "General"
+++

# QueryTributeLeaderboardData

Queries tribute leaderboard data for the specified tribute type and returns the ready state of the data.

## Signature

```lua
QueryTributeLeaderboardData(*[TributeLeaderboardType|#TributeLeaderboardType]* _tributeLeaderboardType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tributeLeaderboardType | [TributeLeaderboardType|#TributeLeaderboardType] | The type of tribute leaderboard to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| readyState | [LeaderboardDataReadyState|#LeaderboardDataReadyState] | The ready state of the tribute leaderboard data. |

## Example

```lua
local readyState = QueryTributeLeaderboardData(LEADERBOARD_DATA_TYPE.TRIBUTE)
if readyState == LEADERBOARD_DATA_READY then
    self:OnTributeLeaderboardDataReceived(queryData.tributeType)
end

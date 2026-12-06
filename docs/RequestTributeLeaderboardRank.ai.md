+++
title = "RequestTributeLeaderboardRank"
api_version = "101051"
category = "General"
+++

# RequestTributeLeaderboardRank

Requests tribute leaderboard rank data and returns the current ready state of the data.

## Signature

```lua
RequestTributeLeaderboardRank()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| readyState | LeaderboardDataReadyState | The ready state of the tribute leaderboard rank data. |

## Example

```lua
local readyState = RequestTributeLeaderboardRank()
if readyState == LEADERBOARD_DATA_READY then
    local playerLeaderboardRank, totalLeaderboardPlayers = GetTributeLeaderboardRankInfo()
end

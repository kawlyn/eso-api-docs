+++
title = "GetTributeLeaderboardLocalPlayerInfo"
api_version = "101051"
category = "General"
+++

# GetTributeLeaderboardLocalPlayerInfo

Returns the current rank and score of the local player for the specified Tribute leaderboard type.

## Signature

```lua
GetTributeLeaderboardLocalPlayerInfo([TributeLeaderboardType|#TributeLeaderboardType] tributeLeaderboardType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tributeLeaderboardType | [TributeLeaderboardType|#TributeLeaderboardType] | The type of Tribute leaderboard to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currentRank | integer | The current rank of the local player. |
| currentScore | integer | The current score of the local player. |

## Example

```lua
local currentRank, currentScore = GetTributeLeaderboardLocalPlayerInfo(tributeLeaderboardType)

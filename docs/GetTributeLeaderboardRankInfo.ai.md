+++
title = "GetTributeLeaderboardRankInfo"
api_version = "101051"
category = "General"
+++

# GetTributeLeaderboardRankInfo

Returns the player's current rank and the total number of players on the Tribute leaderboard.

## Signature

```lua
GetTributeLeaderboardRankInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| playerLeaderboardRank | integer | The player's current rank on the Tribute leaderboard. |
| totalLeaderboardSize | integer | The total number of players on the Tribute leaderboard. |

## Example

```lua
local playerLeaderboardRank, totalLeaderboardSize = GetTributeLeaderboardRankInfo()
local percentile = totalLeaderboardSize == 0 and 100 or playerLeaderboardRank * 100 / totalLeaderboardSize

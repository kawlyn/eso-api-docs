+++
title = "GetBattlegroundLeaderboardLocalPlayerInfo"
api_version = "101051"
category = "General"
+++

# GetBattlegroundLeaderboardLocalPlayerInfo

Returns the current rank and score for the local player on the specified battleground leaderboard type.

## Signature

```lua
GetBattlegroundLeaderboardLocalPlayerInfo(*[BattlegroundLeaderboardType|#BattlegroundLeaderboardType]* _lastBattlegroundLeaderboardType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lastBattlegroundLeaderboardType | BattlegroundLeaderboardType | The type of battleground leaderboard to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currentRank | integer | The current rank of the local player. |
| currentScore | integer | The current score of the local player. |

## Example

```lua
local currentRank, currentScore = GetBattlegroundLeaderboardLocalPlayerInfo(BATTLEGROUND_LEADERBOARD_TYPE_KILL)
if currentRank > 0 then
    d("Your rank is: " .. currentRank)
end

+++
title = "GetNextBattlegroundLeaderboardType"
api_version = "101051"
category = "General"
+++

# GetNextBattlegroundLeaderboardType

Returns the next Battleground Leaderboard type in the sequence after the specified type.

## Signature

```lua
GetNextBattlegroundLeaderboardType(*[BattlegroundLeaderboardType|#BattlegroundLeaderboardType]:nilable* _lastBattlegroundLeaderboardType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lastBattlegroundLeaderboardType | [BattlegroundLeaderboardType|#BattlegroundLeaderboardType]:nilable | The previous leaderboard type to find the next one after. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nextBattlegroundLeaderboardType | [BattlegroundLeaderboardType|#BattlegroundLeaderboardType]:nilable | The next leaderboard type in the sequence. |

## Example

```lua
local function GetNextBattlegroundLeaderboardTypeIter(state, lastBattlegroundLeaderboardType)
    return GetNextBattlegroundLeaderboardType(lastBattlegroundLeaderboardType)
end

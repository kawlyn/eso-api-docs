+++
title = "ShouldShowLeaderboardForBattlegroundLeaderboardType"
api_version = "101051"
category = "General"
+++

# ShouldShowLeaderboardForBattlegroundLeaderboardType

Determines whether a specific battleground leaderboard type should be displayed.

## Signature

```lua
ShouldShowLeaderboardForBattlegroundLeaderboardType(battlegroundLeaderboardType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| battlegroundLeaderboardType | BattlegroundLeaderboardType | The type of battleground leaderboard to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| shouldShow | bool | True if the leaderboard type should be shown, false otherwise. |

## Example

```lua
for battlegroundLeaderboardType in GetNextBattlegroundLeaderboardTypeIter do
    if ShouldShowLeaderboardForBattlegroundLeaderboardType(battlegroundLeaderboardType) then
        -- Logic to show header
    end
end

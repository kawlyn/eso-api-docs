+++
title = "GetRaidOfTheWeekLeaderboardLocalPlayerInfo"
api_version = "101051"
category = "General"
+++

# GetRaidOfTheWeekLeaderboardLocalPlayerInfo

Returns the player's rank and best score for a specific raid category in the weekly raid leaderboard.

## Signature

```lua
GetRaidOfTheWeekLeaderboardLocalPlayerInfo(*[RaidCategory|#RaidCategory]* _raidCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| raidCategory | [RaidCategory|#RaidCategory] | The specific raid category to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rank | integer | The player's current rank in the leaderboard. |
| bestScore | integer | The player's best score for the raid. |

## Example

```lua
local rank, bestScore = GetRaidOfTheWeekLeaderboardLocalPlayerInfo(raidCategory)

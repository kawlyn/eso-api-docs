+++
title = "GetRaidLeaderboardLocalPlayerInfo"
api_version = "101051"
category = "General"
+++

# GetRaidLeaderboardLocalPlayerInfo

Returns the player's rank and best score for a specific raid.

## Signature

```lua
GetRaidLeaderboardLocalPlayerInfo(*integer* _raidId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| raidId | integer | The ID of the raid to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rank | integer | The player's current rank on the leaderboard. |
| bestScore | integer | The player's best score for the raid. |

## Example

```lua
local rank, bestScore = GetRaidLeaderboardLocalPlayerInfo(raidId)

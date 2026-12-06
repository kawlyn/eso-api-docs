+++
title = "GetEndlessDungeonOfTheWeekLeaderboardLocalPlayerInfo"
api_version = "101051"
category = "General"
+++

# GetEndlessDungeonOfTheWeekLeaderboardLocalPlayerInfo

Retrieves the local player's rank and best score for the weekly endless dungeon leaderboard based on the specified group type.

## Signature

```lua
GetEndlessDungeonOfTheWeekLeaderboardLocalPlayerInfo(*[EndlessDungeonGroupType|#EndlessDungeonGroupType]* _endlessDungeonGroupType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| endlessDungeonGroupType | EndlessDungeonGroupType | The group type to query (e.g., Normal, Veteran). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rank | integer | The player's rank on the weekly leaderboard. |
| bestScore | integer | The player's best score for the weekly endless dungeon. |

## Example

```lua
local rank, bestScore = GetEndlessDungeonOfTheWeekLeaderboardLocalPlayerInfo(EndlessDungeonGroupType.Normal)

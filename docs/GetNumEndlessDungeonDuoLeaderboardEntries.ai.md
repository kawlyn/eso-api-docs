+++
title = "GetNumEndlessDungeonDuoLeaderboardEntries"
api_version = "101051"
category = "General"
+++

# GetNumEndlessDungeonDuoLeaderboardEntries

Returns the number of entries for a specific endless dungeon duo leaderboard.

## Signature

```lua
GetNumEndlessDungeonDuoLeaderboardEntries(*integer* _endlessDungeonId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| endlessDungeonId | integer | The ID of the endless dungeon. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| count | integer | The number of entries in the leaderboard. |

## Example

```lua
local count = GetNumEndlessDungeonDuoLeaderboardEntries(categoryData.endlessDungeonId)

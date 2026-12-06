+++
title = "GetNumEndlessDungeonSoloLeaderboardEntries"
api_version = "101051"
category = "General"
+++

# GetNumEndlessDungeonSoloLeaderboardEntries

Returns the number of entries for the solo leaderboard of a specific endless dungeon.

## Signature

```lua
GetNumEndlessDungeonSoloLeaderboardEntries(*integer* _endlessDungeonId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| endlessDungeonId | integer | The ID of the endless dungeon. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| count | integer | The number of entries in the solo leaderboard. |

## Example

```lua
local count = GetNumEndlessDungeonSoloLeaderboardEntries(endlessDungeonId)

+++
title = "GetEndlessDungeonLeaderboardLocalPlayerInfo"
api_version = "101051"
category = "General"
+++

# GetEndlessDungeonLeaderboardLocalPlayerInfo

Retrieves the local player's rank and best score for a specific endless dungeon group type and ID.

## Signature

```lua
GetEndlessDungeonLeaderboardLocalPlayerInfo([EndlessDungeonGroupType|#EndlessDungeonGroupType] endlessDungeonGroupType, integer endlessDungeonId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| endlessDungeonGroupType | EndlessDungeonGroupType | The group type of the endless dungeon. |
| endlessDungeonId | integer | The ID of the endless dungeon. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rank | integer | The player's rank. |
| bestScore | integer | The player's best score. |

## Example

```lua
local rank, bestScore = GetEndlessDungeonLeaderboardLocalPlayerInfo(EndlessDungeonGroupType.Dungeon, 1)

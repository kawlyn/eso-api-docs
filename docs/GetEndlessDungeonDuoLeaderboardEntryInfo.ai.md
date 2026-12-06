+++
title = "GetEndlessDungeonDuoLeaderboardEntryInfo"
api_version = "101051"
category = "General"
+++

# GetEndlessDungeonDuoLeaderboardEntryInfo

Retrieves information for a specific entry in the Duo leaderboard for an endless dungeon.

## Signature

```lua
GetEndlessDungeonDuoLeaderboardEntryInfo(integer endlessDungeonId, luaindex entryIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| endlessDungeonId | integer | The ID of the endless dungeon. |
| entryIndex | luaindex | The index of the leaderboard entry. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| ranking | integer | The ranking of the entry. |
| charName | string | The character name. |
| score | integer | The score of the entry. |
| classId | integer | The class ID of the character. |
| displayName | string | The display name of the character. |
| stage | integer | The stage reached. |
| cycle | integer | The cycle number. |
| arc | integer | The arc number. |

## Example

```lua
local dungeonId = 1
local index = 0
local ranking, charName, score, classId, displayName, stage, cycle, arc = GetEndlessDungeonDuoLeaderboardEntryInfo(dungeonId, index)

+++
title = "GetEndlessDungeonSoloLeaderboardEntryInfo"
api_version = "101051"
category = "General"
+++

# GetEndlessDungeonSoloLeaderboardEntryInfo

Retrieves information for a specific entry in the solo endless dungeon leaderboard.

## Signature

```lua
GetEndlessDungeonSoloLeaderboardEntryInfo(integer endlessDungeonId, luaindex entryIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| endlessDungeonId | integer | The ID of the endless dungeon. |
| entryIndex | luaindex | The index of the leaderboard entry. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| ranking | integer | The player's ranking. |
| charName | string | The character name. |
| score | integer | The player's score. |
| retClassId | integer | The class ID. |
| displayName | string | The display name. |
| stage | integer | The stage reached. |
| cycle | integer | The cycle number. |
| arc | integer | The arc number. |

## Example

```lua
local info = GetEndlessDungeonSoloLeaderboardEntryInfo(1, 0)

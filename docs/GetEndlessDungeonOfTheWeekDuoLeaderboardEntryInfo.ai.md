+++
title = "GetEndlessDungeonOfTheWeekDuoLeaderboardEntryInfo"
api_version = "101051"
category = "General"
+++

# GetEndlessDungeonOfTheWeekDuoLeaderboardEntryInfo

Retrieves information for a specific entry in the weekly duo Endless Dungeon leaderboard.

## Signature

```lua
GetEndlessDungeonOfTheWeekDuoLeaderboardEntryInfo(luaindex entryIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| entryIndex | luaindex | Index of the entry in the leaderboard. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| ranking | integer | The player's ranking. |
| charName | string | The character's name. |
| score | integer | The player's score. |
| classId | integer | The player's class ID. |
| displayName | string | The player's display name. |
| stage | integer | The player's stage. |
| cycle | integer | The player's cycle. |
| arc | integer | The player's arc. |

## Example

```lua
return GetEndlessDungeonOfTheWeekDuoLeaderboardEntryInfo(entryIndex)

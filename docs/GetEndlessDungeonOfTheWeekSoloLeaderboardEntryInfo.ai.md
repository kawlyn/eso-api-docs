+++
title = "GetEndlessDungeonOfTheWeekSoloLeaderboardEntryInfo"
api_version = "101051"
category = "General"
+++

# GetEndlessDungeonOfTheWeekSoloLeaderboardEntryInfo

Retrieves information for a specific entry in the solo leaderboard for the weekly endless dungeon.

## Signature

```lua
GetEndlessDungeonOfTheWeekSoloLeaderboardEntryInfo(luaindex entryIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| entryIndex | luaindex | Index of the leaderboard entry. |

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
local ranking, charName, score, retClassId, displayName, stage, cycle, arc = GetEndlessDungeonOfTheWeekSoloLeaderboardEntryInfo(entryIndex)

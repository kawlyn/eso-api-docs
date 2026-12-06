+++
title = "GetScoreboardEntryInfo"
api_version = "101051"
category = "General"
+++

# GetScoreboardEntryInfo

Retrieves information about a specific entry in the scoreboard, including the character name, display name, team, and whether the entry belongs to the local player.

## Signature

```lua
GetScoreboardEntryInfo(luaindex entryIndex, luaindex:nilable roundIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| entryIndex | luaindex | The index of the scoreboard entry. |
| roundIndex | luaindex:nilable | The index of the round. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| characterName | string | The character name of the entry. |
| displayName | string | The display name of the entry. |
| team | [BattlegroundTeam|#BattlegroundTeam] | The team associated with the entry. |
| isLocalPlayer | bool | True if the entry belongs to the local player. |

## Example

```lua
local numScoreboardEntries = GetNumScoreboardEntries(roundIndex)
for entryIndex = 1, numScoreboardEntries do
    local characterName, displayName, battlegroundTeam, isLocalPlayer = GetScoreboardEntryInfo(entryIndex, roundIndex)
end

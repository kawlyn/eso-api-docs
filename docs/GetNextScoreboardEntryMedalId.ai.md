+++
title = "GetNextScoreboardEntryMedalId"
api_version = "101051"
category = "General"
+++

# GetNextScoreboardEntryMedalId

Returns the next medal ID for a specific scoreboard entry and round, starting from a given last medal ID.

## Signature

```lua
GetNextScoreboardEntryMedalId(luaindex entryIndex, luaindex:nilable roundIndex, integer:nilable lastMedalId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| entryIndex | luaindex | The index of the scoreboard entry. |
| roundIndex | luaindex:nilable | The index of the round. |
| lastMedalId | integer:nilable | The last medal ID to start searching from. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nextMedalId | integer:nilable | The next medal ID in the sequence, or nil if no more medals exist. |

## Example

```lua
local nextMedal = GetNextScoreboardEntryMedalId(1, 1, 0)

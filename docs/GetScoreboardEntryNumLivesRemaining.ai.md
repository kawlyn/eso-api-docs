+++
title = "GetScoreboardEntryNumLivesRemaining"
api_version = "101051"
category = "General"
+++

# GetScoreboardEntryNumLivesRemaining

Retrieves the number of lives remaining for a specific scoreboard entry, optionally for a specific round.

## Signature

```lua
GetScoreboardEntryNumLivesRemaining(luaindex entryIndex, luaindex:nilable roundIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| entryIndex | luaindex | Index of the scoreboard entry. |
| roundIndex | luaindex:nilable | Index of the round, or nil for the current round. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numLivesRemaining | integer | Number of lives remaining for the entry. |

## Example

```lua
local lives = GetScoreboardEntryNumLivesRemaining(entryIndex, roundIndex)

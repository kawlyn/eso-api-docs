+++
title = "GetNumScoreboardEntries"
api_version = "101051"
category = "General"
+++

# GetNumScoreboardEntries

Returns the number of entries in the scoreboard for the specified round.

## Signature

```lua
GetNumScoreboardEntries(luaindex:nilable roundIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| roundIndex | luaindex:nilable | The index of the round to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numItems | integer | The number of entries in the scoreboard. |

## Example

```lua
local roundIndex = showAggregate and GetCurrentBattlegroundRoundIndex() or self.viewedRound
local numScoreboardEntries = GetNumScoreboardEntries(roundIndex)

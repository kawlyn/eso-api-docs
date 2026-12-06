+++
title = "GetScoreboardEntryScoreByType"
api_version = "101051"
category = "General"
+++

# GetScoreboardEntryScoreByType

Retrieves the score value for a specific scoreboard entry type.

## Signature

```lua
GetScoreboardEntryScoreByType(luaindex entryIndex, [ScoreTrackerEntryType|#ScoreTrackerEntryType] scoreType, luaindex:nilable roundIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| entryIndex | luaindex | The index of the scoreboard entry. |
| scoreType | [ScoreTrackerEntryType|#ScoreTrackerEntryType] | The type of score to retrieve. |
| roundIndex | luaindex:nilable | The specific round index (optional). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| score | integer | The integer score value for the specified type. |

## Example

```lua
local entryIndex = 1
local scoreType = SCORE_TRACKER_TYPE_SCORE
local roundIndex = 1
local score = GetScoreboardEntryScoreByType(entryIndex, scoreType, roundIndex)

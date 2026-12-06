+++
title = "GetBattlegroundCumulativeScoreForScoreboardEntryByType"
api_version = "101051"
category = "General"
+++

# GetBattlegroundCumulativeScoreForScoreboardEntryByType

Retrieves the cumulative score for a specific scoreboard entry type.

## Signature

```lua
GetBattlegroundCumulativeScoreForScoreboardEntryByType(luaindex entryIndex, [ScoreTrackerEntryType|#ScoreTrackerEntryType] scoreType, luaindex:nilable roundIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| entryIndex | luaindex | The index of the scoreboard entry. |
| scoreType | ScoreTrackerEntryType | The type of score to retrieve. |
| roundIndex | luaindex:nilable | The index of the round. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| score | integer | The cumulative score value. |

## Example

```lua
local score = GetBattlegroundCumulativeScoreForScoreboardEntryByType(entryIndex, SCORE_TRACKER_TYPE_SCORE, roundIndex)

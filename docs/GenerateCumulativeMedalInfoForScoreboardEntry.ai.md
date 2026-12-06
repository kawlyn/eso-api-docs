+++
title = "GenerateCumulativeMedalInfoForScoreboardEntry"
api_version = "101051"
category = "General"
+++

# GenerateCumulativeMedalInfoForScoreboardEntry

Generates cumulative medal information for a specific scoreboard entry.

## Signature

```lua
GenerateCumulativeMedalInfoForScoreboardEntry(*luaindex* _entryIndex_, *luaindex:nilable* _roundIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| entryIndex | luaindex | The index of the scoreboard entry. |
| roundIndex | luaindex:nilable | The index of the round, if applicable. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
if showAggregateScores then
    GenerateCumulativeMedalInfoForScoreboardEntry(entryIndex, roundIndex)
end

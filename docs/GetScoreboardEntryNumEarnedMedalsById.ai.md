+++
title = "GetScoreboardEntryNumEarnedMedalsById"
api_version = "101051"
category = "General"
+++

# GetScoreboardEntryNumEarnedMedalsById

Returns the number of times a specific medal was earned for a given scoreboard entry and round.

## Signature

```lua
GetScoreboardEntryNumEarnedMedalsById(luaindex entryIndex, integer medalId, luaindex:nilable roundIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| entryIndex | luaindex | The index of the scoreboard entry. |
| medalId | integer | The ID of the medal. |
| roundIndex | luaindex:nilable | The index of the round (optional). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| count | integer | The number of earned medals. |

## Example

```lua
GetNumEarnedMedalsById = function(medalId)
    return GetScoreboardEntryNumEarnedMedalsById(entryIndex, medalId, roundIndex)
end

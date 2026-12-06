+++
title = "GetNextBattlegroundCumulativeMedalId"
api_version = "101051"
category = "General"
+++

# GetNextBattlegroundCumulativeMedalId

Returns the next cumulative medal ID in the sequence after the specified medal ID.

## Signature

```lua
GetNextBattlegroundCumulativeMedalId(*integer:nilable* _lastMedalId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lastMedalId | integer:nilable | The last medal ID to check from. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nextMedalId | integer:nilable | The next cumulative medal ID in the sequence. |

## Example

```lua
GetNextScoreboardEntryMedalIdIter = function(state, lastMedalId)
    return GetNextBattlegroundCumulativeMedalId(lastMedalId)
end

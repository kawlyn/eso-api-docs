+++
title = "GetNextRaidLeaderboardId"
api_version = "101051"
category = "General"
+++

# GetNextRaidLeaderboardId

Returns the next raid leaderboard ID for the specified category, starting from the provided last ID.

## Signature

```lua
GetNextRaidLeaderboardId(*[RaidCategory|#RaidCategory]* _raidCategory_, *integer:nilable* _lastRaidId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| raidCategory | [RaidCategory|#RaidCategory] | The category of the raid leaderboard. |
| lastRaidId | integer:nilable | The previous ID to start searching from; nil returns the first ID. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nextRaidId | integer:nilable | The next ID in the sequence, or nil if no more entries exist. |

## Example

```lua
local function iterator(state, lastRaidId)
    return GetNextRaidLeaderboardId(raidCategory, lastRaidId)
end

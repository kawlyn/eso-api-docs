+++
title = "GetNumTrialLeaderboardEntries"
api_version = "101051"
category = "General"
+++

# GetNumTrialLeaderboardEntries

Returns the number of entries for a specific trial leaderboard based on the provided raid ID.

## Signature

```lua
GetNumTrialLeaderboardEntries(*integer* _raidId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| raidId | integer | The ID of the trial raid. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| count | integer | The number of entries in the trial leaderboard. |

## Example

```lua
local count = GetNumTrialLeaderboardEntries(raidId)

+++
title = "GetNumChallengeLeaderboardEntries"
api_version = "101051"
category = "General"
+++

# GetNumChallengeLeaderboardEntries

Returns the number of entries on the challenge leaderboard for a specific raid.

## Signature

```lua
GetNumChallengeLeaderboardEntries(raidId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| raidId | integer | The ID of the raid. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| count | integer | The number of entries on the challenge leaderboard. |

## Example

```lua
local count = GetNumChallengeLeaderboardEntries(raidId)

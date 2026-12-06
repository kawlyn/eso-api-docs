+++
title = "GetChallengeLeaderboardEntryInfo"
api_version = "101051"
category = "General"
+++

# GetChallengeLeaderboardEntryInfo

Retrieves information for a specific entry in a raid challenge leaderboard.

## Signature

```lua
GetChallengeLeaderboardEntryInfo(*integer* _raidId_, *luaindex* _entryIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| raidId | integer | The ID of the raid challenge. |
| entryIndex | luaindex | The index of the entry to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| ranking | integer | The player's rank. |
| charName | string | The character name. |
| time | integer | The completion time. |
| retClassId | integer | The class ID. |
| allianceId | integer | The alliance ID. |
| displayName | string | The display name. |

## Example

```lua
local info = GetChallengeLeaderboardEntryInfo(raidId, entryIndex)

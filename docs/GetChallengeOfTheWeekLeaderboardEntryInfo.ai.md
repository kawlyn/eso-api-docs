+++
title = "GetChallengeOfTheWeekLeaderboardEntryInfo"
api_version = "101051"
category = "General"
+++

# GetChallengeOfTheWeekLeaderboardEntryInfo

Retrieves information about a specific entry in the weekly challenge leaderboard.

## Signature

```lua
GetChallengeOfTheWeekLeaderboardEntryInfo(*luaindex* _entryIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| entryIndex | luaindex | The index of the leaderboard entry. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| ranking | integer | The rank of the entry. |
| charName | string | The character name of the entry. |
| time | integer | The time of the entry. |
| retClassId | integer | The class ID of the entry. |
| allianceId | integer | The alliance ID of the entry. |
| displayName | string | The display name of the entry. |

## Example

```lua
local ranking, charName, time, retClassId, allianceId, displayName = GetChallengeOfTheWeekLeaderboardEntryInfo(entryIndex)

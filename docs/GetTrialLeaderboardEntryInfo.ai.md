+++
title = "GetTrialLeaderboardEntryInfo"
api_version = "101051"
category = "General"
+++

# GetTrialLeaderboardEntryInfo

Returns information about a specific entry in a trial leaderboard.

## Signature

```lua
GetTrialLeaderboardEntryInfo(*integer* _raidId_, *luaindex* _entryIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| raidId | integer | None |
| entryIndex | luaindex | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| ranking | integer | None |
| charName | string | None |
| time | integer | None |
| classId | integer | None |
| allianceId | integer | None |
| displayName | string | None |

## Example

```lua
return GetTrialLeaderboardEntryInfo(categoryData.raidId, entryIndex)

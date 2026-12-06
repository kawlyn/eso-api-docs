+++
title = "GetRaidLeaderboardUISortIndex"
api_version = "101051"
category = "General"
+++

# GetRaidLeaderboardUISortIndex

Returns the sort index for a specific raid entry in the raid leaderboard UI.

## Signature

```lua
GetRaidLeaderboardUISortIndex(*[RaidCategory|#RaidCategory]* _raidCategory_, *integer* _raidId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| raidCategory | [RaidCategory|#RaidCategory] | The category of the raid leaderboard. |
| raidId | integer | The ID of the raid. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| uiSortIndex | luaindex | The sort index for the raid entry. |

## Example

```lua
local uiSortIndex = GetRaidLeaderboardUISortIndex(raidCategory, raidId)

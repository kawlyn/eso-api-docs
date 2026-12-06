+++
title = "GetRaidOfTheWeekLeaderboardInfo"
api_version = "101051"
category = "General"
+++

# GetRaidOfTheWeekLeaderboardInfo

Retrieves the name and ID of the weekly raid for the specified category.

## Signature

```lua
GetRaidOfTheWeekLeaderboardInfo([RaidCategory|#RaidCategory] raidCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| raidCategory | [RaidCategory|#RaidCategory] | The raid category to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the weekly raid. |
| raidId | integer | The ID of the weekly raid. |

## Example

```lua
local name, raidId = GetRaidOfTheWeekLeaderboardInfo(raidCategory)

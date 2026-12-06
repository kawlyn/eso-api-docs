+++
title = "GetNumRaidLeaderboards"
api_version = "101051"
category = "General"
+++

# GetNumRaidLeaderboards

Returns the number of raid leaderboards and a boolean indicating if weekly data exists for the specified raid category.

## Signature

```lua
GetNumRaidLeaderboards(*[RaidCategory|#RaidCategory]* _raidCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| raidCategory | [RaidCategory|#RaidCategory] | The raid category to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| count | integer | The number of raids for the category. |
| hasWeekly | bool | A boolean indicating if weekly data is available. |

## Example

```lua
local numRaids, hasWeekly = GetNumRaidLeaderboards(raidCategory)

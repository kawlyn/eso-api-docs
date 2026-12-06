+++
title = "GetTrialOfTheWeekLeaderboardEntryInfo"
api_version = "101051"
category = "General"
+++

# GetTrialOfTheWeekLeaderboardEntryInfo

Retrieves information for a specific entry in the Trial of the Week leaderboard.

## Signature

```lua
GetTrialOfTheWeekLeaderboardEntryInfo(luaindex entryIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| entryIndex | luaindex | The index of the leaderboard entry. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| ranking | integer | The player's rank. |
| charName | string | The character's name. |
| time | integer | The completion time. |
| classId | integer | The class ID of the player. |
| allianceId | integer | The alliance ID of the player. |
| displayName | string | The display name of the player. |

## Example

```lua
local function GetSingleRaidEntryInfo(entryIndex, categoryData)
    if categoryData.raidCategory == RAID_CATEGORY_TRIAL then
        if categoryData.isWeekly then
            return GetTrialOfTheWeekLeaderboardEntryInfo(entryIndex)
        else
            return GetTrialLeaderboardEntryInfo(categoryData.raidId, entryIndex)
        end
    elseif categoryData.raidCategory == RAID_CATEGORY_CHALLENGE then
    end
end

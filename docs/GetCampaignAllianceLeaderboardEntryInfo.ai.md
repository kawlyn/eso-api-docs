+++
title = "GetCampaignAllianceLeaderboardEntryInfo"
api_version = "101051"
category = "General"
+++

# GetCampaignAllianceLeaderboardEntryInfo

Returns information about a specific entry in the alliance leaderboard for a campaign.

## Signature

```lua
GetCampaignAllianceLeaderboardEntryInfo(integer campaignId, [Alliance|#Alliance] alliance, luaindex entryIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign. |
| alliance | [Alliance|#Alliance] | The alliance to query. |
| entryIndex | luaindex | The index of the entry in the leaderboard. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPlayer | bool | True if the entry belongs to the player. |
| ranking | integer | The rank of the entry. |
| charName | string | The character name. |
| alliancePoints | integer | The alliance points earned. |
| classId | integer | The class ID of the character. |
| displayName | string | The display name of the character. |
| achievedEmperorAlliance | [Alliance|#Alliance] | The alliance for which the player achieved emperor status. |

## Example

```lua
local isPlayer, rank, name, points, classId, displayName = GetCampaignAllianceLeaderboardEntryInfo(campaignId, ALLIANCE, 1)
if isPlayer then
    print("Your rank is: " .. rank)
end

+++
title = "GetCampaignLeaderboardEntryInfo"
api_version = "101051"
category = "General"
+++

# GetCampaignLeaderboardEntryInfo

Retrieves information about a specific entry in a campaign's leaderboard.

## Signature

```lua
GetCampaignLeaderboardEntryInfo(integer campaignId, luaindex entryIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign. |
| entryIndex | luaindex | The index of the leaderboard entry. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPlayer | bool | True if the entry belongs to the player. |
| ranking | integer | The rank of the entry. |
| charName | string | The character name of the entry. |
| alliancePoints | integer | The alliance points of the entry. |
| classId | integer | The class ID of the entry. |
| alliance | [Alliance|#Alliance] | The alliance of the entry. |
| displayName | string | The display name of the entry. |

## Example

```lua
local isPlayer, rank, name, points, class, alliance, displayName = GetCampaignLeaderboardEntryInfo(123, 0)

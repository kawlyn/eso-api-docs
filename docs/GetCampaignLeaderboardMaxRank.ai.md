+++
title = "GetCampaignLeaderboardMaxRank"
api_version = "101051"
category = "General"
+++

# GetCampaignLeaderboardMaxRank

Returns the maximum rank value for a specific campaign's leaderboard.

## Signature

```lua
GetCampaignLeaderboardMaxRank(*integer* _campaignId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| maxRank | integer | The highest rank number in the campaign leaderboard. |

## Example

```lua
local maxRank = GetCampaignLeaderboardMaxRank(campaignId)
print("Maximum rank is: " .. maxRank)

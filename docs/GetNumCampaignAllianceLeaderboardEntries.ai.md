+++
title = "GetNumCampaignAllianceLeaderboardEntries"
api_version = "101051"
category = "General"
+++

# GetNumCampaignAllianceLeaderboardEntries

Returns the number of entries in the alliance leaderboard for a specific campaign.

## Signature

```lua
GetNumCampaignAllianceLeaderboardEntries(*integer* _campaignId_, *[Alliance|#Alliance]* _alliance_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign. |
| alliance | [Alliance|#Alliance] | The alliance to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| entryCount | integer | The number of entries in the alliance leaderboard. |

## Example

```lua
local numEntries = GetNumCampaignAllianceLeaderboardEntries(campaignId, ALLIANCE_ALDMERI)

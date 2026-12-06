+++
title = "GetNumCampaignLeaderboardEntries"
api_version = "101051"
category = "General"
+++

# GetNumCampaignLeaderboardEntries

Returns the number of entries in the specified campaign's leaderboard.

## Signature

```lua
GetNumCampaignLeaderboardEntries(*integer* _campaignId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| entryCount | integer | The number of entries. |

## Example

```lua
local campaignId = 12345
local count = GetNumCampaignLeaderboardEntries(campaignId)
print("Number of entries: " .. count)

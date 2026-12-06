+++
title = "GetTributePlayerCampaignRank"
api_version = "101051"
category = "General"
+++

# GetTributePlayerCampaignRank

Returns the player's current rank tier in the Tribute campaign.

## Signature

```lua
GetTributePlayerCampaignRank(*id64:nilable* _campaignKey_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignKey | id64:nilable |  |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tributeCampaignRank | [TributeTier|#TributeTier] |  |

## Example

```lua
local playerRankCurrent = GetTributePlayerCampaignRank()

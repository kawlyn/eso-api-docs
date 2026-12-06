+++
title = "GetPlayerCampaignRewardTierInfo"
api_version = "101051"
category = "General"
+++

# GetPlayerCampaignRewardTierInfo

Returns information about the player's current reward tier and progress towards the next tier in a specific campaign.

## Signature

```lua
GetPlayerCampaignRewardTierInfo(*integer* _campaignId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| earnedTier | integer | The current reward tier the player has achieved. |
| nextTierProgress | integer | The current progress value towards the next reward tier. |
| nextTierTotal | integer | The total value required to reach the next reward tier. |

## Example

```lua
local currentTier, nextTierProgress, nextTierTotal = GetPlayerCampaignRewardTierInfo(campaignId)
print("Current Tier: " .. currentTier)
print("Progress: " .. nextTierProgress .. "/" .. nextTierTotal)

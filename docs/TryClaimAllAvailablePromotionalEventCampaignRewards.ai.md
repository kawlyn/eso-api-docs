+++
title = "TryClaimAllAvailablePromotionalEventCampaignRewards"
api_version = "101051"
category = "General"
+++

# TryClaimAllAvailablePromotionalEventCampaignRewards

Attempts to claim all available rewards for a promotional event campaign.

## Signature

```lua
TryClaimAllAvailablePromotionalEventCampaignRewards(id64 campaignKey)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignKey | id64 | The key identifying the promotional event campaign. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local campaignKey = 1234567890
TryClaimAllAvailablePromotionalEventCampaignRewards(campaignKey)

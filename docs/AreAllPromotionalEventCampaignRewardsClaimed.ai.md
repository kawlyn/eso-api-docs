+++
title = "AreAllPromotionalEventCampaignRewardsClaimed"
api_version = "101051"
category = "General"
+++

# AreAllPromotionalEventCampaignRewardsClaimed

Checks whether all rewards for a specific promotional event campaign have been claimed.

## Signature

```lua
AreAllPromotionalEventCampaignRewardsClaimed(*id64* _campaignKey_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignKey | id64 | The unique identifier for the promotional event campaign. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| areAllClaimed | bool | True if all rewards have been claimed, false otherwise. |

## Example

```lua
local allClaimed = AreAllPromotionalEventCampaignRewardsClaimed(campaignKey)

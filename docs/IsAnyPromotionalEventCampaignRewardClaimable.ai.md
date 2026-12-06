+++
title = "IsAnyPromotionalEventCampaignRewardClaimable"
api_version = "101051"
category = "General"
+++

# IsAnyPromotionalEventCampaignRewardClaimable

Checks if any promotional event campaign reward is claimable for the specified campaign.

## Signature

```lua
IsAnyPromotionalEventCampaignRewardClaimable(id64 campaignKey)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignKey | id64 | The unique identifier of the campaign. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isAnyClaimable | bool | True if any promotional event campaign reward is claimable, otherwise false. |

## Example

```lua
local campaignKey = 12345678901234567890
local isAnyClaimable = IsAnyPromotionalEventCampaignRewardClaimable(campaignKey)
if isAnyClaimable then
    print("Rewards are claimable")
end

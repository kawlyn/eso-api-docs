+++
title = "GetPromotionalEventCampaignProgress"
api_version = "101051"
category = "General"
+++

# GetPromotionalEventCampaignProgress

Retrieves the number of activities completed and the capstone reward flags for a specific promotional event campaign.

## Signature

```lua
GetPromotionalEventCampaignProgress(id64 campaignKey)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignKey | id64 | The campaign key to check progress for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numActivitiesCompleted | integer | The number of activities completed. |
| capstoneRewardFlags | [PromotionalEventRewardFlags|#PromotionalEventRewardFlags] | The flags indicating the status of the capstone reward. |

## Example

```lua
local numActivitiesCompleted, capstoneRewardFlags = GetPromotionalEventCampaignProgress(campaignKey)

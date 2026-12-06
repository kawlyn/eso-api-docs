+++
title = "GetPromotionalEventCampaignInfo"
api_version = "101051"
category = "General"
+++

# GetPromotionalEventCampaignInfo

Retrieves information about a promotional event campaign, including its ID, activity and milestone counts, and capstone reward details.

## Signature

```lua
GetPromotionalEventCampaignInfo(id64 campaignKey)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignKey | id64 | The key identifying the promotional event campaign. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the promotional event campaign. |
| numActivities | integer | The number of activities available in the campaign. |
| numMilestones | integer | The number of milestones available in the campaign. |
| capstoneCompletionThreshold | integer | The threshold required to complete the capstone. |
| capstoneRewardId | integer | The ID of the capstone reward. |
| capstoneRewardQuantity | integer | The quantity of the capstone reward. |

## Example

```lua
local campaignId, numActivities, numMilestones, capstoneCompletionThreshold, capstoneRewardId, capstoneRewardQuantity = GetPromotionalEventCampaignInfo(campaignKey)

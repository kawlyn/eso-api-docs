+++
title = "GetPromotionalEventCampaignMilestoneInfo"
api_version = "101051"
category = "General"
+++

# GetPromotionalEventCampaignMilestoneInfo

Returns the completion threshold, reward ID, and reward quantity for a specific promotional event campaign milestone.

## Signature

```lua
GetPromotionalEventCampaignMilestoneInfo(id64 campaignKey, luaindex milestoneIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignKey | id64 | The campaign key for the promotional event. |
| milestoneIndex | luaindex | The index of the milestone within the campaign. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| completionThreshold | integer | The number required to complete the milestone. |
| rewardId | integer | The ID of the reward associated with the milestone. |
| rewardQuantity | integer | The quantity of the reward associated with the milestone. |

## Example

```lua
completionThreshold, rewardId, rewardQuantity = GetPromotionalEventCampaignMilestoneInfo(campaignKey, milestoneIndex)

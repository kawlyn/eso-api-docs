+++
title = "GetPromotionalEventCampaignMilestoneRewardFlags"
api_version = "101051"
category = "General"
+++

# GetPromotionalEventCampaignMilestoneRewardFlags

Retrieves the reward flags for a specific milestone in a promotional event campaign.

## Signature

```lua
GetPromotionalEventCampaignMilestoneRewardFlags(id64 campaignKey, luaindex milestoneIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignKey | id64 | The campaign key. |
| milestoneIndex | luaindex | The index of the milestone. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardFlags | [PromotionalEventRewardFlags] | The reward flags. |

## Example

```lua
local rewardFlags = GetPromotionalEventCampaignMilestoneRewardFlags(campaignKey, milestoneIndex)

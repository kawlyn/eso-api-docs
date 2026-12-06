+++
title = "GetPromotionalEventCampaignActivityProgress"
api_version = "101051"
category = "General"
+++

# GetPromotionalEventCampaignActivityProgress

Returns the progress and reward flags for a specific activity within a promotional event campaign.

## Signature

```lua
GetPromotionalEventCampaignActivityProgress(id64 campaignKey, luaindex activityIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignKey | id64 | The campaign key. |
| activityIndex | luaindex | The index of the activity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| progress | integer | The current progress of the activity. |
| rewardFlags | [PromotionalEventRewardFlags|#PromotionalEventRewardFlags] | Flags indicating the reward status. |

## Example

```lua
local progress, rewardFlags = GetPromotionalEventCampaignActivityProgress(campaignKey, activityIndex)

+++
title = "GetPromotionalEventCampaignActivityInfo"
api_version = "101051"
category = "General"
+++

# GetPromotionalEventCampaignActivityInfo

Retrieves information about a specific activity within a promotional event campaign, including its ID, display name, description, completion threshold, and associated rewards.

## Signature

```lua
GetPromotionalEventCampaignActivityInfo(id64 campaignKey, luaindex activityIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignKey | id64 | The key identifying the campaign. |
| activityIndex | luaindex | The index of the activity within the campaign. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| activityId | integer | The unique identifier for the activity. |
| displayName | string | The display name of the activity. |
| description | string | The description of the activity. |
| completionThreshold | integer | The number required to complete the activity. |
| rewardId | integer | The identifier of the reward. |
| rewardQuantity | integer | The quantity of the reward. |

## Example

```lua
local activityId, displayName, description, completionThreshold, rewardId, rewardQuantity = GetPromotionalEventCampaignActivityInfo(campaignKey, activityIndex)

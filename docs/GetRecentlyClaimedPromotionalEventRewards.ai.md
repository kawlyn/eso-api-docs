+++
title = "GetRecentlyClaimedPromotionalEventRewards"
api_version = "101051"
category = "General"
+++

# GetRecentlyClaimedPromotionalEventRewards

Retrieves a table of recently claimed promotional event rewards for a specific campaign.

## Signature

```lua
GetRecentlyClaimedPromotionalEventRewards(id64 campaignKey)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignKey | id64 | The campaign key to check for recently claimed rewards. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| type | [PromotionalEventCampaignComponentType|#PromotionalEventCampaignComponentType] | The reward type. |
| index | luaindex | The reward index. |

## Example

```lua
local rewardKeys = { GetRecentlyClaimedPromotionalEventRewards(campaignKey) }

+++
title = "GetPromotionalEventPersonalCampaignPrimaryRewardData"
api_version = "101051"
category = "General"
+++

# GetPromotionalEventPersonalCampaignPrimaryRewardData

Retrieves data for a specific primary reward in a promotional event personal campaign.

## Signature

```lua
GetPromotionalEventPersonalCampaignPrimaryRewardData(*[PromotionalEventsPersonalCampaignType|#PromotionalEventsPersonalCampaignType]* _personalCampaignType_, *luaindex* _rewardIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| personalCampaignType | [PromotionalEventsPersonalCampaignType|#PromotionalEventsPersonalCampaignType] | The type of promotional event personal campaign. |
| rewardIndex | luaindex | The index of the reward to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignKey | id64 | The key of the campaign associated with the reward. |
| componentType | [PromotionalEventCampaignComponentType|#PromotionalEventCampaignComponentType] | The type of the campaign component. |
| index | luaindex | The index of the component. |

## Example

```lua
local personalCampaignType = PROMOTIONAL_EVENTS_PERSONAL_CAMPAIGN_TYPE_RETURNING_PLAYER
local numRewards = GetNumPromotionalEventPersonalCampaignPrimaryRewards(personalCampaignType)
for i = 1, numRewards do
    local campaignKey, componentType, index = GetPromotionalEventPersonalCampaignPrimaryRewardData(personalCampaignType, i)
    -- Use campaignKey, componentType, and index
end

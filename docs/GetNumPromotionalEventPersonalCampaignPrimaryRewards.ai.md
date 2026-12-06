+++
title = "GetNumPromotionalEventPersonalCampaignPrimaryRewards"
api_version = "101051"
category = "General"
+++

# GetNumPromotionalEventPersonalCampaignPrimaryRewards

Returns the number of primary rewards available for a specific promotional event personal campaign type.

## Signature

```lua
GetNumPromotionalEventPersonalCampaignPrimaryRewards(*[PromotionalEventsPersonalCampaignType|#PromotionalEventsPersonalCampaignType]* _personalCampaignType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| personalCampaignType | [PromotionalEventsPersonalCampaignType|#PromotionalEventsPersonalCampaignType] | The type of promotional event personal campaign to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numRewards | integer | The number of primary rewards available for the specified campaign type. |

## Example

```lua
local numPrimaryRewards = GetNumPromotionalEventPersonalCampaignPrimaryRewards(PROMOTIONAL_EVENTS_PERSONAL_CAMPAIGN_TYPE_RETURNING_PLAYER)

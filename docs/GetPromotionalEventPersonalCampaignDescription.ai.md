+++
title = "GetPromotionalEventPersonalCampaignDescription"
api_version = "101051"
category = "General"
+++

# GetPromotionalEventPersonalCampaignDescription

Returns the description string for a specific promotional event personal campaign.

## Signature

```lua
GetPromotionalEventPersonalCampaignDescription(*[PromotionalEventsPersonalCampaignType|#PromotionalEventsPersonalCampaignType]* _personalCampaignType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| personalCampaignType | PromotionalEventsPersonalCampaignType | The type of personal campaign to get the description for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The description string for the campaign. |

## Example

```lua
local description = GetPromotionalEventPersonalCampaignDescription(PromotionalEventsPersonalCampaignType.CampaignType1)

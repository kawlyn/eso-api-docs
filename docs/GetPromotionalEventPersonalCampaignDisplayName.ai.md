+++
title = "GetPromotionalEventPersonalCampaignDisplayName"
api_version = "101051"
category = "General"
+++

# GetPromotionalEventPersonalCampaignDisplayName

Returns the display name for a promotional event personal campaign based on the provided campaign type.

## Signature

```lua
GetPromotionalEventPersonalCampaignDisplayName(*[PromotionalEventsPersonalCampaignType|#PromotionalEventsPersonalCampaignType]* _personalCampaignType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| personalCampaignType | PromotionalEventsPersonalCampaignType | The type of promotional event personal campaign. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the promotional event personal campaign. |

## Example

```lua
local displayName = GetPromotionalEventPersonalCampaignDisplayName(PROMOTIONAL_EVENTS_PERSONAL_CAMPAIGN_TYPE_RETURNING_PLAYER)

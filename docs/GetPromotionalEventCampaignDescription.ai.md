+++
title = "GetPromotionalEventCampaignDescription"
api_version = "101051"
category = "General"
+++

# GetPromotionalEventCampaignDescription

Retrieves the description text for a promotional event campaign.

## Signature

```lua
GetPromotionalEventCampaignDescription(campaignId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the promotional event campaign. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The description text of the promotional event campaign. |

## Example

```lua
local campaignId = 1
local description = GetPromotionalEventCampaignDescription(campaignId)

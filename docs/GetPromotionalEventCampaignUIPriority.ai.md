+++
title = "GetPromotionalEventCampaignUIPriority"
api_version = "101051"
category = "General"
+++

# GetPromotionalEventCampaignUIPriority

Returns the UI priority level for a specific promotional event campaign.

## Signature

```lua
GetPromotionalEventCampaignUIPriority(campaignId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the promotional event campaign. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| uiPriority | integer | The UI priority level for the campaign. |

## Example

```lua
local uiPriority = GetPromotionalEventCampaignUIPriority(campaignId)

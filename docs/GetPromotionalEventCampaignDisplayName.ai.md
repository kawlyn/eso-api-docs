+++
title = "GetPromotionalEventCampaignDisplayName"
api_version = "101051"
category = "General"
+++

# GetPromotionalEventCampaignDisplayName

Returns the display name of a promotional event campaign based on the provided campaign ID.

## Signature

```lua
GetPromotionalEventCampaignDisplayName(campaignId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the promotional event campaign. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the promotional event campaign. |

## Example

```lua
local displayName = GetPromotionalEventCampaignDisplayName(12345)

+++
title = "GetPromotionalEventCampaignLargeBackgroundFileIndex"
api_version = "101051"
category = "General"
+++

# GetPromotionalEventCampaignLargeBackgroundFileIndex

Returns the index of the large background texture file for a specific promotional event campaign.

## Signature

```lua
GetPromotionalEventCampaignLargeBackgroundFileIndex(campaignId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the promotional event campaign. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| backgroundFile | textureName | The index of the large background texture file for the campaign. |

## Example

```lua
local largeBackgroundFileIndex = GetPromotionalEventCampaignLargeBackgroundFileIndex(campaignId)

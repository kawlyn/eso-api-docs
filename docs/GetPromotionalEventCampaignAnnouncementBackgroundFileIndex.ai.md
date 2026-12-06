+++
title = "GetPromotionalEventCampaignAnnouncementBackgroundFileIndex"
api_version = "101051"
category = "General"
+++

# GetPromotionalEventCampaignAnnouncementBackgroundFileIndex

Returns the index of the background file used for promotional event campaign announcements.

## Signature

```lua
GetPromotionalEventCampaignAnnouncementBackgroundFileIndex(*integer* _campaignId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| backgroundFile | textureName | The index of the background file. |

## Example

```lua
local announcementBackgroundFileIndex = GetPromotionalEventCampaignAnnouncementBackgroundFileIndex(campaignId)

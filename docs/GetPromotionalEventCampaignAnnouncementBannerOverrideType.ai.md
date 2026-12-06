+++
title = "GetPromotionalEventCampaignAnnouncementBannerOverrideType"
api_version = "101051"
category = "General"
+++

# GetPromotionalEventCampaignAnnouncementBannerOverrideType

Returns the announcement banner override type for a promotional event campaign.

## Signature

```lua
GetPromotionalEventCampaignAnnouncementBannerOverrideType(*id64* _campaignKey_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignKey | id64 | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| overrideType | AnnouncementBannerOverrideType | None |

## Example

```lua
local announcementBannerOverrideType = GetPromotionalEventCampaignAnnouncementBannerOverrideType(campaignKey)

+++
title = "FlagPromotionalEventPersonalCampaignAnnouncementSeen"
api_version = "101051"
category = "General"
+++

# FlagPromotionalEventPersonalCampaignAnnouncementSeen

Marks the promotional event personal campaign announcement as seen.

## Signature

```lua
FlagPromotionalEventPersonalCampaignAnnouncementSeen()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
function ZO_LowLevelPlayerScreen_Shared:OnHiding()
    FlagPromotionalEventPersonalCampaignAnnouncementSeen()
end

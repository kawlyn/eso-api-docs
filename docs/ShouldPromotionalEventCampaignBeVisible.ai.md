+++
title = "ShouldPromotionalEventCampaignBeVisible"
api_version = "101051"
category = "General"
+++

# ShouldPromotionalEventCampaignBeVisible

Determines whether a specific promotional event campaign should be visible.

## Signature

```lua
ShouldPromotionalEventCampaignBeVisible(*id64* _campaignKey_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignKey | id64 | The unique identifier for the campaign. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| shouldPromotionalEventCampaignBeVisible | bool | True if the campaign should be visible, false otherwise. |

## Example

```lua
local shouldBeVisible = ShouldPromotionalEventCampaignBeVisible(campaignKey)

+++
title = "IsReturningPlayerPromotionalEventsCampaign"
api_version = "101051"
category = "General"
+++

# IsReturningPlayerPromotionalEventsCampaign

Checks if a specific promotional campaign is designated as a returning player campaign.

## Signature

```lua
IsReturningPlayerPromotionalEventsCampaign(id64 campaignKey)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignKey | id64 | The campaign key to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isReturningPlayerCampaign | bool | True if the campaign is a returning player campaign, otherwise false. |

## Example

```lua
local isReturningPlayerCampaign = IsReturningPlayerPromotionalEventsCampaign(self.campaignKey)

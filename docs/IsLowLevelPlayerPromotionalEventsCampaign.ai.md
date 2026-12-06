+++
title = "IsLowLevelPlayerPromotionalEventsCampaign"
api_version = "101051"
category = "General"
+++

# IsLowLevelPlayerPromotionalEventsCampaign

Checks if the specified promotional campaign is designated for low-level players.

## Signature

```lua
IsLowLevelPlayerPromotionalEventsCampaign(*id64* _campaignKey_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignKey | id64 | The campaign key to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isLowLevelPlayerCampaign | bool | True if the campaign is for low-level players, false otherwise. |

## Example

```lua
local isLowLevelPlayerCampaign = IsLowLevelPlayerPromotionalEventsCampaign(campaignKey)

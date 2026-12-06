+++
title = "GetSecondsRemainingInPromotionalEventCampaign"
api_version = "101051"
category = "General"
+++

# GetSecondsRemainingInPromotionalEventCampaign

Returns the number of seconds remaining in a promotional event campaign.

## Signature

```lua
GetSecondsRemainingInPromotionalEventCampaign(id64 campaignKey)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignKey | id64 | The campaign key for the promotional event campaign. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| secondsRemaining | integer | The number of seconds remaining in the promotional event campaign. |

## Example

```lua
local secondsRemaining = GetSecondsRemainingInPromotionalEventCampaign(campaignKey)

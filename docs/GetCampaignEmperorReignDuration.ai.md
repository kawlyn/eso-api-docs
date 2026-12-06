+++
title = "GetCampaignEmperorReignDuration"
api_version = "101051"
category = "General"
+++

# GetCampaignEmperorReignDuration

Returns the length of the current emperor's reign for a specific campaign.

## Signature

```lua
GetCampaignEmperorReignDuration(*integer* _campaignId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| durationInSeconds | integer | The length of the current emperor's reign in seconds. |

## Example

```lua
local duration = GetCampaignEmperorReignDuration(campaignId)

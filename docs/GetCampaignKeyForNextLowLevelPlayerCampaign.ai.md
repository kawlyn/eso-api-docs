+++
title = "GetCampaignKeyForNextLowLevelPlayerCampaign"
api_version = "101051"
category = "General"
+++

# GetCampaignKeyForNextLowLevelPlayerCampaign

Returns the campaign key for the next low-level player campaign based on the provided campaign ID.

## Signature

```lua
GetCampaignKeyForNextLowLevelPlayerCampaign(*integer* _campaignId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the current campaign. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignKey | id64:nilable | The campaign key for the next low-level player campaign, or nil. |

## Example

```lua
local currentCampaignId = 12345
local nextCampaignKey = GetCampaignKeyForNextLowLevelPlayerCampaign(currentCampaignId)

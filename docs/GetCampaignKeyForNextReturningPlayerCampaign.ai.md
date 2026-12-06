+++
title = "GetCampaignKeyForNextReturningPlayerCampaign"
api_version = "101051"
category = "General"
+++

# GetCampaignKeyForNextReturningPlayerCampaign

Returns the campaign key for the next returning player campaign based on the provided campaign ID.

## Signature

```lua
GetCampaignKeyForNextReturningPlayerCampaign(integer campaignId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignKey | id64:nilable | The key of the next returning player campaign, or nil. |

## Example

```lua
local campaignKey = GetCampaignKeyForNextReturningPlayerCampaign(12345)

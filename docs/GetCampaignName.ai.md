+++
title = "GetCampaignName"
api_version = "101051"
category = "General"
+++

# GetCampaignName

Returns the name of the campaign associated with the specified campaign ID.

## Signature

```lua
GetCampaignName(*integer* _campaignId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignName | string | The name of the campaign. |

## Example

```lua
local campaignId = 1
local campaignName = GetCampaignName(campaignId)

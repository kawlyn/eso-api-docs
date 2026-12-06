+++
title = "GetCampaignUnderdogLeaderAlliance"
api_version = "101051"
category = "General"
+++

# GetCampaignUnderdogLeaderAlliance

Returns the alliance that is currently the underdog leader in a specific campaign.

## Signature

```lua
GetCampaignUnderdogLeaderAlliance(*integer* _campaignId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| alliance | [Alliance|#Alliance] | The alliance that is the underdog leader. |

## Example

```lua
local alliance = GetCampaignUnderdogLeaderAlliance(campaignId)

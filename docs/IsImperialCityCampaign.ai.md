+++
title = "IsImperialCityCampaign"
api_version = "101051"
category = "General"
+++

# IsImperialCityCampaign

Determines if the specified campaign ID corresponds to the Imperial City campaign.

## Signature

```lua
IsImperialCityCampaign(campaignId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isImperialCityCampaign | bool | True if the campaign is the Imperial City campaign, otherwise false. |

## Example

```lua
local isImperial = IsImperialCityCampaign(campaignId)

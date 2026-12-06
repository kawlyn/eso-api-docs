+++
title = "GetTotalCampaignHoldings"
api_version = "101051"
category = "General"
+++

# GetTotalCampaignHoldings

Returns the total number of a specific type of holding controlled by a specific alliance in a campaign.

## Signature

```lua
GetTotalCampaignHoldings(*integer* _campaignId_, *[CampaignHoldingType|#CampaignHoldingType]* _holdingType_, *[Alliance|#Alliance]* _alliance_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign. |
| holdingType | [CampaignHoldingType|#CampaignHoldingType] | The type of holding to count. |
| alliance | [Alliance|#Alliance] | The alliance to check holdings for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| holdingsControlled | integer | The total number of holdings of the specified type controlled by the specified alliance. |

## Example

```lua
local numKeeps = GetTotalCampaignHoldings(campaignId, HOLDINGTYPE_KEEP, ALLIANCE_ALDMERI)

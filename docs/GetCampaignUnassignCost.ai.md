+++
title = "GetCampaignUnassignCost"
api_version = "101051"
category = "General"
+++

# GetCampaignUnassignCost

Returns the cost required to unassign a campaign, based on the specified unassign type.

## Signature

```lua
GetCampaignUnassignCost(campaignUnassignType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignUnassignType | CampaignUnassignRequestType | The type of unassign request. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| cost | integer | The cost in the respective currency (alliance points or gold). |

## Example

```lua
local alliancePointCost = GetCampaignUnassignCost(CAMPAIGN_UNASSIGN_TYPE_HOME_USE_ALLIANCE_POINTS)
local goldCost = GetCampaignUnassignCost(CAMPAIGN_UNASSIGN_TYPE_HOME_USE_GOLD)

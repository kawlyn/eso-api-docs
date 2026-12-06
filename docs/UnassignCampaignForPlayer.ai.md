+++
title = "UnassignCampaignForPlayer"
api_version = "101051"
category = "General"
+++

# UnassignCampaignForPlayer

Unassigns the player from a campaign based on the specified cost type.

## Signature

```lua
UnassignCampaignForPlayer([CampaignUnassignRequestType|#CampaignUnassignRequestType] campaignUnassignType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignUnassignType | [CampaignUnassignRequestType|#CampaignUnassignRequestType] | Determines the cost type for unassigning from the campaign, such as using alliance points or gold. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local useAlliancePoints = true
if useAlliancePoints then
    UnassignCampaignForPlayer(CAMPAIGN_UNASSIGN_TYPE_HOME_USE_ALLIANCE_POINTS)
else
    UnassignCampaignForPlayer(CAMPAIGN_UNASSIGN_TYPE_HOME_USE_GOLD)
end

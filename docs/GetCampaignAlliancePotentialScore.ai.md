+++
title = "GetCampaignAlliancePotentialScore"
api_version = "101051"
category = "General"
+++

# GetCampaignAlliancePotentialScore

Retrieves the potential score for a specific alliance within a campaign.

## Signature

```lua
GetCampaignAlliancePotentialScore(*integer* _campaignId_, *[Alliance|#Alliance]* _alliance_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign. |
| alliance | [Alliance|#Alliance] | The alliance to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| potentialScore | integer | The potential score for the specified alliance. |

## Example

```lua
local potentialScore = GetCampaignAlliancePotentialScore(campaignId, ALLIANCE_DAGGERFALL)

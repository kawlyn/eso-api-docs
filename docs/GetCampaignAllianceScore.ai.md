+++
title = "GetCampaignAllianceScore"
api_version = "101051"
category = "General"
+++

# GetCampaignAllianceScore

Retrieves the current score for a specific alliance in a campaign.

## Signature

```lua
GetCampaignAllianceScore(*integer* _campaignId_, *[Alliance|#Alliance]* _alliance_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign. |
| alliance | [Alliance|#Alliance] | The alliance to get the score for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| score | integer | The current score for the specified alliance. |

## Example

```lua
local score = GetCampaignAllianceScore(campaignId, ALLIANCE_DAGGERFALL)

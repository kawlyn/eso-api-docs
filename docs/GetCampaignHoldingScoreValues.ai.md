+++
title = "GetCampaignHoldingScoreValues"
api_version = "101051"
category = "General"
+++

# GetCampaignHoldingScoreValues

Retrieves the score values for campaign holdings, including keeps, resources, outposts, and artifacts, for a specified campaign.

## Signature

```lua
GetCampaignHoldingScoreValues(*integer* _campaignId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| keepValue | integer | The score value for the campaign keeps. |
| resourceValue | integer | The score value for the campaign resources. |
| outpostValue | integer | The score value for the campaign outposts. |
| defensiveArtifactValue | integer | The score value for defensive campaign artifacts. |
| offensiveArtifactValue | integer | The score value for offensive campaign artifacts. |

## Example

```lua
local keepValue, resourceValue, outpostValue, defensiveArtifactValue, offensiveArtifactValue = GetCampaignHoldingScoreValues(campaignId)

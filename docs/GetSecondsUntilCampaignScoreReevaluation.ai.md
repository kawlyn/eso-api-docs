+++
title = "GetSecondsUntilCampaignScoreReevaluation"
api_version = "101051"
category = "General"
+++

# GetSecondsUntilCampaignScoreReevaluation

Returns the number of seconds remaining until the campaign score is reevaluated for the specified campaign.

## Signature

```lua
GetSecondsUntilCampaignScoreReevaluation(*integer* _campaignId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| seconds | integer | The number of seconds remaining. |

## Example

```lua
local seconds = GetSecondsUntilCampaignScoreReevaluation(campaignId)

+++
title = "GetCampaignRulesetId"
api_version = "101051"
category = "General"
+++

# GetCampaignRulesetId

Returns the ID of the ruleset for a specific campaign.

## Signature

```lua
GetCampaignRulesetId(*integer* _campaignId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rulesetId | integer | The ID of the ruleset for the specified campaign. |

## Example

```lua
local campaignId = GetSelectionCampaignId(1)
local rulesetId = GetCampaignRulesetId(campaignId)

+++
title = "GetCampaignRulesetDescription"
api_version = "101051"
category = "General"
+++

# GetCampaignRulesetDescription

Returns the description string for a specific campaign ruleset ID.

## Signature

```lua
GetCampaignRulesetDescription(*integer* _rulesetId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rulesetId | integer | The ID of the campaign ruleset. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The description text of the campaign ruleset. |

## Example

```lua
self.rules:SetText(GetCampaignRulesetDescription(rulesetId))

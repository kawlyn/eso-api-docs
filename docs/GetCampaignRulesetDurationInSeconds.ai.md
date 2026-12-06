+++
title = "GetCampaignRulesetDurationInSeconds"
api_version = "101051"
category = "General"
+++

# GetCampaignRulesetDurationInSeconds

Returns the duration of a campaign ruleset in seconds.

## Signature

```lua
GetCampaignRulesetDurationInSeconds(*integer* _rulesetId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rulesetId | integer | The ID of the campaign ruleset. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| duration | integer | The duration of the campaign ruleset in seconds. |

## Example

```lua
local duration = GetCampaignRulesetDurationInSeconds(rulesetId)

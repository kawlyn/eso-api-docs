+++
title = "GetCampaignRulesetName"
api_version = "101051"
category = "General"
+++

# GetCampaignRulesetName

Returns the name of a campaign ruleset given its ID.

## Signature

```lua
GetCampaignRulesetName(*integer* _rulesetId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rulesetId | integer | The ID of the campaign ruleset. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the campaign ruleset. |

## Example

```lua
local rulesetName = GetCampaignRulesetName(12345)
d("Ruleset name: " .. rulesetName)

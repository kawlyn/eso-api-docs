+++
title = "GetCampaignRulesetType"
api_version = "101051"
category = "General"
+++

# GetCampaignRulesetType

Returns the type of a campaign ruleset based on the provided ruleset ID.

## Signature

```lua
GetCampaignRulesetType(*integer* _rulesetId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rulesetId | integer | The ID of the campaign ruleset. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rulesetType | CampaignRulesetType | The type of the specified ruleset. |

## Example

```lua
local rulesetType = GetCampaignRulesetType(12345)

+++
title = "GetCampaignRulesetNumImperialKeeps"
api_version = "101051"
category = "General"
+++

# GetCampaignRulesetNumImperialKeeps

Returns the number of imperial keeps owned by a specific alliance in a campaign ruleset.

## Signature

```lua
GetCampaignRulesetNumImperialKeeps(*integer* _rulesetId_, *[Alliance|#Alliance]* _alliance_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rulesetId | integer | The ID of the campaign ruleset. |
| alliance | [Alliance|#Alliance] | The alliance to check for imperial keeps. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numKeeps | integer | The number of imperial keeps owned by the specified alliance. |

## Example

```lua
local rulesetId = 1
local playerAlliance = ALLIANCE_ALLIANCE
local numKeeps = GetCampaignRulesetNumImperialKeeps(rulesetId, playerAlliance)

+++
title = "GetCampaignRulesetImperialKeepId"
api_version = "101051"
category = "General"
+++

# GetCampaignRulesetImperialKeepId

Returns the ID of the imperial keep for a specific campaign ruleset, alliance, and index.

## Signature

```lua
GetCampaignRulesetImperialKeepId(integer rulesetId, [Alliance|#Alliance] alliance, luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rulesetId | integer | The ID of the campaign ruleset. |
| alliance | [Alliance|#Alliance] | The alliance to query. |
| index | luaindex | The index of the keep. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the imperial keep. |

## Example

```lua
local keepId = GetCampaignRulesetImperialKeepId(rulesetId, playerAlliance, index)

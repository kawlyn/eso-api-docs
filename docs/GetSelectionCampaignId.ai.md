+++
title = "GetSelectionCampaignId"
api_version = "101051"
category = "General"
+++

# GetSelectionCampaignId

Returns the campaign ID for a selection campaign index.

## Signature

```lua
GetSelectionCampaignId(*luaindex* _campaignIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignIndex | luaindex | The index of the selection campaign. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the selection campaign. |

## Example

```lua
for selectionIndex = 1, GetNumSelectionCampaigns() do
    local campaignId = GetSelectionCampaignId(selectionIndex)
    local rulesetId = GetCampaignRulesetId(campaignId)
end

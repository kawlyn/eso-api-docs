+++
title = "GetSelectionCampaignPopulationData"
api_version = "101051"
category = "General"
+++

# GetSelectionCampaignPopulationData

Retrieves the estimated population count for a specific campaign and alliance.

## Signature

```lua
GetSelectionCampaignPopulationData(*luaindex* _campaignIndex_, *[Alliance|#Alliance]* _alliance_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignIndex | luaindex | The index of the campaign. |
| alliance | [Alliance|#Alliance] | The alliance to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currentPopulationEstimate | [CampaignPopulationType|#CampaignPopulationType] | The estimated population count for the specified campaign and alliance. |

## Example

```lua
local pop1 = GetSelectionCampaignPopulationData(1, 1)
local pop2 = GetSelectionCampaignPopulationData(1, 2)
local pop3 = GetSelectionCampaignPopulationData(1, 3)

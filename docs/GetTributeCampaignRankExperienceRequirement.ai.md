+++
title = "GetTributeCampaignRankExperienceRequirement"
api_version = "101051"
category = "General"
+++

# GetTributeCampaignRankExperienceRequirement

Returns the experience requirement for a specific tribute campaign rank.

## Signature

```lua
GetTributeCampaignRankExperienceRequirement(*[TributeTier|#TributeTier]* _tributeCampaignRank_, *id64:nilable* _campaignKey_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tributeCampaignRank | [TributeTier|#TributeTier] | The rank tier to check. |
| campaignKey | id64:nilable | The campaign identifier. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| experienceRequirement | integer | The experience requirement for the specified rank. |

## Example

```lua
local currentRank = TRIBUTE_TIER_GOLD
local nextRank = TRIBUTE_TIER_PLATINUM
local campaignKey = GetCampaignKey("Imperial City")

local currentXP = GetTributeCampaignRankExperienceRequirement(currentRank, campaignKey)
local nextXP = GetTributeCampaignRankExperienceRequirement(nextRank, campaignKey)
local xpNeeded = nextXP - currentXP

+++
title = "SetEmperorBonusAbility"
api_version = "101051"
category = "General"
+++

# SetEmperorBonusAbility

Sets the Emperor bonus ability on a tooltip based on the provided rank index.

## Signature

```lua
SetEmperorBonusAbility(*integer* _rankIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rankIndex | integer | The rank index of the Emperor bonus ability. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SkillTooltip:SetEmperorBonusAbility(ZO_CampaignBonuses_GetEmperorBonusRank(CAMPAIGN_BONUSES.campaignBonuses:GetCurrentCampaignId()))

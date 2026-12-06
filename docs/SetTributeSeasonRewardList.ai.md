+++
title = "SetTributeSeasonRewardList"
api_version = "101051"
category = "General"
+++

# SetTributeSeasonRewardList

Sets the list of season rewards for a tooltip.

## Signature

```lua
SetTributeSeasonRewardList(*[TributeTier|#TributeTier]* _tributeTier_, *integer* _rewardListId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tributeTier | [TributeTier|#TributeTier] | The tier of the tribute season rewards. |
| rewardListId | integer | The ID of the reward list to display. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local rewardListId = row.data:GetRewardListId()
local tributeTier = row.data:GetRewardsTierId()
InformationTooltip:SetTributeSeasonRewardList(tributeTier, rewardListId)

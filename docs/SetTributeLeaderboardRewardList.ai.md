+++
title = "SetTributeLeaderboardRewardList"
api_version = "101051"
category = "General"
+++

# SetTributeLeaderboardRewardList

Sets the reward list for Tribute Leaderboard rewards on a tooltip.

## Signature

```lua
SetTributeLeaderboardRewardList(*integer* _rewardListId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardListId | integer | The ID of the reward list to display. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
InformationTooltip:SetTributeLeaderboardRewardList(rewardListId)

+++
title = "SetRewardList"
api_version = "101051"
category = "General"
+++

# SetRewardList

Sets the reward list to display on the preview reward list screen.

## Signature

```lua
SetRewardList(*integer* _rewardListId_)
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
PREVIEW_REWARD_LIST_SCREEN_GAMEPAD:SetRewardList(rewardListId)

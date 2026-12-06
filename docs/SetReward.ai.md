+++
title = "SetReward"
api_version = "101051"
category = "General"
+++

# SetReward

Sets the reward data displayed on a tooltip.

## Signature

```lua
SetReward(*integer* _rewardId_, *integer* _quantity_, *[RewardDisplayFlags|#RewardDisplayFlags]* _displayFlags_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The ID of the reward to display. |
| quantity | integer | The quantity of the reward to display. |
| displayFlags | [RewardDisplayFlags|#RewardDisplayFlags] | Flags determining how the reward is displayed. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local rewardId = 1
local quantity = 1
local displayFlags = REWARD_DISPLAY_FLAG_DEFAULT
InformationTooltip:SetReward(rewardId, quantity, displayFlags)

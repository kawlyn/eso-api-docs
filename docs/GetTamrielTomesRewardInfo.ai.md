+++
title = "GetTamrielTomesRewardInfo"
api_version = "101051"
category = "General"
+++

# GetTamrielTomesRewardInfo

Retrieves information about a specific reward in the Tamriel Tomes reward track, including the reward ID, quantity, cost, display quality, and whether to hide the quality.

## Signature

```lua
GetTamrielTomesRewardInfo(*integer* _rewardTrackId_, *luaindex* _tierIndex_, *[RewardTrackComponent|#RewardTrackComponent]* _rewardTrackComponent_, *luaindex* _rewardIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardTrackId | integer | The ID of the reward track. |
| tierIndex | luaindex | The index of the reward track tier. |
| rewardTrackComponent | [RewardTrackComponent|#RewardTrackComponent] | The reward track component. |
| rewardIndex | luaindex | The index of the reward within the tier component. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The ID of the reward. |
| overrideAmount | integer | The overridden amount of the reward. |
| cost | integer | The cost of the reward. |
| displayQuality | [ItemDisplayQuality|#ItemDisplayQuality] | The display quality of the reward. |
| hideQuality | bool | Whether to hide the quality of the reward. |

## Example

```lua
local rewardId, rewardQuantity, rewardCost, rewardDisplayQuality, hideRewardQuality = GetTamrielTomesRewardInfo(rewardTrackId, rewardTier, rewardComponent, rewardIndex)
```

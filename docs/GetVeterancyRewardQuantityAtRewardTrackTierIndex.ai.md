+++
title = "GetVeterancyRewardQuantityAtRewardTrackTierIndex"
api_version = "101051"
category = "General"
+++

# GetVeterancyRewardQuantityAtRewardTrackTierIndex

Returns the quantity of a specific reward at a given tier index within a reward track.

## Signature

```lua
GetVeterancyRewardQuantityAtRewardTrackTierIndex(*integer* _rewardTrackId_, *luaindex* _tierIndex_, *luaindex* _rewardIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardTrackId | integer | The ID of the reward track. |
| tierIndex | luaindex | The index of the tier within the reward track. |
| rewardIndex | luaindex | The index of the specific reward within the tier. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardQuantity | integer | The quantity of the reward. |

## Example

```lua
local quantity = GetVeterancyRewardQuantityAtRewardTrackTierIndex(rewardTrackId, tierIndex, rewardIndex)

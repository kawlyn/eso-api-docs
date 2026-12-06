+++
title = "GetVeterancyRewardDefIdAtRewardTrackTierIndex"
api_version = "101051"
category = "General"
+++

# GetVeterancyRewardDefIdAtRewardTrackTierIndex

Returns the definition ID of a reward at a specific tier and reward index within a veterancy reward track.

## Signature

```lua
GetVeterancyRewardDefIdAtRewardTrackTierIndex(*integer* _rewardTrackId_, *luaindex* _tierIndex_, *luaindex* _rewardIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardTrackId | integer | The ID of the veterancy reward track. |
| tierIndex | luaindex | The index of the tier within the reward track. |
| rewardIndex | luaindex | The index of the specific reward within the tier. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardDefId | integer | The definition ID of the reward. |

## Example

```lua
local rewardDefId = GetVeterancyRewardDefIdAtRewardTrackTierIndex(rewardTrackId, tierIndex, rewardIndex)

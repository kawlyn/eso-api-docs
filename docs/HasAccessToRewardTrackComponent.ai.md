+++
title = "HasAccessToRewardTrackComponent"
api_version = "101051"
category = "General"
+++

# HasAccessToRewardTrackComponent

Checks if the player has access to a specific component of a reward track.

## Signature

```lua
HasAccessToRewardTrackComponent(*[RewardTrackType|#RewardTrackType]* _rewardTrackType_, *luaindex* _referenceTrackIndex_, *[RewardTrackComponent|#RewardTrackComponent]* _rewardTrackComponent_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardTrackType | [RewardTrackType|#RewardTrackType] | The type of the reward track. |
| referenceTrackIndex | luaindex | The index of the reward track. |
| rewardTrackComponent | [RewardTrackComponent|#RewardTrackComponent] | The component of the reward track. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasAccess | bool | `true` if the player has access to the component, otherwise `false`. |

## Example

```lua
local hasAccess = HasAccessToRewardTrackComponent(REWARD_TRACK_TYPE_TAMRIEL_TOMES, 1, REWARD_TRACK_COMPONENT_TOME)

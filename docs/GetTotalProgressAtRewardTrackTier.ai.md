+++
title = "GetTotalProgressAtRewardTrackTier"
api_version = "101051"
category = "General"
+++

# GetTotalProgressAtRewardTrackTier

Returns the total progress value for a specific tier of a reward track.

## Signature

```lua
GetTotalProgressAtRewardTrackTier(*integer* _rewardTrackId_, *luaindex* _tierIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardTrackId | integer | The ID of the reward track. |
| tierIndex | luaindex | The index of the tier. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| totalProgress | integer | The total progress for the specified tier. |

## Example

```lua
local totalProgress = GetTotalProgressAtRewardTrackTier(rewardTrackId, tierIndex)

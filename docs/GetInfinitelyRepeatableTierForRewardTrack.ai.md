+++
title = "GetInfinitelyRepeatableTierForRewardTrack"
api_version = "101051"
category = "General"
+++

# GetInfinitelyRepeatableTierForRewardTrack

Returns the index of the infinitely repeatable tier for a specific reward track.

## Signature

```lua
GetInfinitelyRepeatableTierForRewardTrack(*integer* _rewardTrackId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardTrackId | integer | The ID of the reward track to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| infinitelyRepeatableTier | luaindex | The index of the infinitely repeatable tier for the specified reward track. |

## Example

```lua
local isMaxRank = self.index == GetInfinitelyRepeatableTierForRewardTrack(self.rewardTrackId)
local repeatableRankIndex = GetInfinitelyRepeatableTierForRewardTrack(self.rewardTrackId)

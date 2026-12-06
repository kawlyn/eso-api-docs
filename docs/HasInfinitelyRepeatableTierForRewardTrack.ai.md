+++
title = "HasInfinitelyRepeatableTierForRewardTrack"
api_version = "101051"
category = "General"
+++

# HasInfinitelyRepeatableTierForRewardTrack

Checks if a specific reward track has an infinitely repeatable tier.

## Signature

```lua
HasInfinitelyRepeatableTierForRewardTrack(*integer* _rewardTrackId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardTrackId | integer | The ID of the reward track to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasInfinitelyRepeatableTier | bool | True if the reward track has an infinitely repeatable tier, otherwise false. |

## Example

```lua
local hasRepeatable = HasInfinitelyRepeatableTierForRewardTrack(12345)

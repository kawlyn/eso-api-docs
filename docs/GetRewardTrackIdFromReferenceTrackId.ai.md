+++
title = "GetRewardTrackIdFromReferenceTrackId"
api_version = "101051"
category = "General"
+++

# GetRewardTrackIdFromReferenceTrackId

Converts a reference track ID and type into the corresponding reward track ID.

## Signature

```lua
GetRewardTrackIdFromReferenceTrackId(*[RewardTrackType|#RewardTrackType]* _rewardTrackType_, *integer* _referenceTrackId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardTrackType | [RewardTrackType|#RewardTrackType] | The type of reward track. |
| referenceTrackId | integer | The reference ID of the track. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardTrackId | integer | The ID of the reward track. |

## Example

```lua
local trackId = GetRewardTrackIdFromReferenceTrackId(REWARD_TRACK_TYPE_TAMRIEL_TOMES, 123)

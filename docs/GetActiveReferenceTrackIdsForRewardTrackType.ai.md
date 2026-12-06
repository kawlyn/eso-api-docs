+++
title = "GetActiveReferenceTrackIdsForRewardTrackType"
api_version = "101051"
category = "General"
+++

# GetActiveReferenceTrackIdsForRewardTrackType

Returns the active reference track ID for the specified reward track type.

## Signature

```lua
GetActiveReferenceTrackIdsForRewardTrackType(*[RewardTrackType|#RewardTrackType]* _rewardTrackType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardTrackType | [RewardTrackType] | The type of reward track to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| referenceTrackId | integer | The active reference track ID for the specified reward track type. |

## Example

```lua
local trackId = GetActiveReferenceTrackIdsForRewardTrackType(REWARD_TRACK_TYPE_AVA_VETERANCY)

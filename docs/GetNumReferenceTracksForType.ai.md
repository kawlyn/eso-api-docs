+++
title = "GetNumReferenceTracksForType"
api_version = "101051"
category = "General"
+++

# GetNumReferenceTracksForType

Returns the number of reference tracks for a specific reward track type.

## Signature

```lua
GetNumReferenceTracksForType(*[RewardTrackType|#RewardTrackType]* _rewardTrackType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardTrackType | [RewardTrackType|#RewardTrackType] | The type of reward track to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numReferenceTracksForType | integer | The number of reference tracks for the specified type. |

## Example

```lua
local numAvailableTomes = GetNumReferenceTracksForType(REWARD_TRACK_TYPE_TAMRIEL_TOMES)
for tomeIndex = 1, numAvailableTomes do
    local tomeId = GetReferenceTrackIdFromIndex(REWARD_TRACK_TYPE_TAMRIEL_TOMES, tomeIndex)
    table.insert(availableTomeIds, tomeId)
end

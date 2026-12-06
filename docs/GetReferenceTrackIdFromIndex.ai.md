+++
title = "GetReferenceTrackIdFromIndex"
api_version = "101051"
category = "General"
+++

# GetReferenceTrackIdFromIndex

Returns the ID of a reference track based on its type and index.

## Signature

```lua
GetReferenceTrackIdFromIndex(*[RewardTrackType|#RewardTrackType]* _rewardTrackType_, *luaindex* _referenceTrackIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardTrackType | [RewardTrackType|#RewardTrackType] | The type of reward track to query. |
| referenceTrackIndex | luaindex | The index of the track within the specified type. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| referenceTrackId | integer | The ID of the reference track at the specified index. |

## Example

```lua
local numAvailableTomes = GetNumReferenceTracksForType(REWARD_TRACK_TYPE_TAMRIEL_TOMES)
for i = 1, numAvailableTomes do
    local trackId = GetReferenceTrackIdFromIndex(REWARD_TRACK_TYPE_TAMRIEL_TOMES, i)
    print("Track ID: " .. trackId)
end

+++
title = "GetNumBaseTiersForRewardTrack"
api_version = "101051"
category = "General"
+++

# GetNumBaseTiersForRewardTrack

Returns the number of base tiers in the specified reward track.

## Signature

```lua
GetNumBaseTiersForRewardTrack(*integer* _rewardTrackId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardTrackId | integer | The ID of the reward track. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numTiers | integer | The number of base tiers in the reward track. |

## Example

```lua
local numTiers = GetNumBaseTiersForRewardTrack(rewardTrackId)

+++
title = "GetTotalNumTiersForRewardTrack"
api_version = "101051"
category = "General"
+++

# GetTotalNumTiersForRewardTrack

Returns the total number of tiers for a specific reward track.

## Signature

```lua
GetTotalNumTiersForRewardTrack(rewardTrackId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardTrackId | integer | The ID of the reward track. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numTiers | integer | The total number of tiers in the reward track. |

## Example

```lua
local rewardTrackId = 1
local numRewardTiers = GetTotalNumTiersForRewardTrack(rewardTrackId)

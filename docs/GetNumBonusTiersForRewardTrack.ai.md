+++
title = "GetNumBonusTiersForRewardTrack"
api_version = "101051"
category = "General"
+++

# GetNumBonusTiersForRewardTrack

Returns the number of bonus tiers for a specific reward track.

## Signature

```lua
GetNumBonusTiersForRewardTrack(*integer* _rewardTrackId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardTrackId | integer | The ID of the reward track. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numTiers | integer | The number of bonus tiers. |

## Example

```lua
local numTiers = GetNumBonusTiersForRewardTrack(rewardTrackId)

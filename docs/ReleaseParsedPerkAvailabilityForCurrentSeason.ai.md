+++
title = "ReleaseParsedPerkAvailabilityForCurrentSeason"
api_version = "101051"
category = "General"
+++

# ReleaseParsedPerkAvailabilityForCurrentSeason

Releases the parsed perk availability data for the current season, typically followed by a request to refresh the data.

## Signature

```lua
ReleaseParsedPerkAvailabilityForCurrentSeason()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
self.veterancyTrackId = GetActiveReferenceTrackIdsForRewardTrackType(self.trackType)
self.rewardTrackId = GetRewardTrackIdFromReferenceTrackId(REWARD_TRACK_TYPE_AVA_VETERANCY, self.veterancyTrackId)
self.veterancyTrackIndex = GetReferenceTrackIndex(self.trackType, self.veterancyTrackId)

ReleaseParsedPerkAvailabilityForCurrentSeason()
RequestParsedPerkAvailabilityForCurrentSeason()

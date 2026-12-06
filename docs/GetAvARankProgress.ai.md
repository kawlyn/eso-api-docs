+++
title = "GetAvARankProgress"
api_version = "101051"
category = "General"
+++

# GetAvARankProgress

Calculates the progress thresholds between sub-ranks and ranks based on the provided rank points.

## Signature

```lua
GetAvARankProgress(*integer* _currentRankPoints_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| currentRankPoints | integer | The current number of Alliance War rank points. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| subRankStartsAt | integer | The number of points required to start the next sub-rank. |
| nextSubRankAt | integer | The number of points required to reach the next sub-rank. |
| rankStartsAt | integer | The number of points required to start the next rank. |
| nextRankAt | integer | The number of points required to reach the next rank. |

## Example

```lua
local rankPoints = GetUnitAvARankPoints("player")
local _, _, rankStartsAt, nextRankAt = GetAvARankProgress(rankPoints)
if rankPoints >= nextRankAt then
    -- Logic to handle reaching the next rank
end

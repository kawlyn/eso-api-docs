+++
title = "GetNumPointsNeededForAvARank"
api_version = "101051"
category = "General"
+++

# GetNumPointsNeededForAvARank

Returns the total number of points required to reach a specific Alliance War rank.

## Signature

```lua
GetNumPointsNeededForAvARank(*integer* _rank_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rank | integer | The Alliance War rank to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numPointsRequired | integer | The total number of points required to reach the specified rank. |

## Example

```lua
local currentRank = 5
local pointsForRank = GetNumPointsNeededForAvARank(currentRank)
local pointsForNextRank = GetNumPointsNeededForAvARank(currentRank + 1)

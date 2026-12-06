+++
title = "SetGuildFinderChampionPointsFilterValues"
api_version = "101051"
category = "Guilds"
+++

# SetGuildFinderChampionPointsFilterValues

Sets the minimum and maximum champion points for the guild finder search filter.

## Signature

```lua
SetGuildFinderChampionPointsFilterValues(*integer* _minChampionPoints_, *integer* _maxChampionPoints_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| minChampionPoints | integer | The minimum champion points value. |
| maxChampionPoints | integer | The maximum champion points value. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local minCP = 100
local maxCP = 500
SetGuildFinderChampionPointsFilterValues(minCP, maxCP)

+++
title = "SetGuildFinderPlayTimeFilters"
api_version = "101051"
category = "Guilds"
+++

# SetGuildFinderPlayTimeFilters

Sets the playtime filters for the guild finder based on the specified start and end times.

## Signature

```lua
SetGuildFinderPlayTimeFilters(startTime, endTime)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| startTime | integer | The start time filter value. |
| endTime | integer | The end time filter value. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local startTimeHour = 10
local endTimeHour = 22
SetGuildFinderPlayTimeFilters(startTimeHour, endTimeHour)

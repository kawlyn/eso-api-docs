+++
title = "GetUnitRace"
api_version = "101051"
category = "General"
+++

# GetUnitRace

Returns the race string of the specified unit.

## Signature

```lua
GetUnitRace(*string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the unit to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| race | string | The race string of the unit. |

## Example

```lua
local raceClassControl = titleSectionControl:GetNamedChild("RaceClass")
raceClassControl:SetText(zo_strformat(SI_STATS_RACE_CLASS, GetUnitRace("player"), GetUnitClass("player")))

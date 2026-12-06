+++
title = "GetUnitEffectiveChampionPoints"
api_version = "101051"
category = "General"
+++

# GetUnitEffectiveChampionPoints

Returns the effective champion points for the specified unit.

## Signature

```lua
GetUnitEffectiveChampionPoints(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the target unit. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| championPoints | integer | The effective champion points of the unit. |

## Example

```lua
local points = GetUnitEffectiveChampionPoints("player")

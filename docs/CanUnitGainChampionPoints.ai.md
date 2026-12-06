+++
title = "CanUnitGainChampionPoints"
api_version = "101051"
category = "General"
+++

# CanUnitGainChampionPoints

Checks if a specified unit is currently able to gain champion points.

## Signature

```lua
CanUnitGainChampionPoints(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canGainChampionPoints | bool | True if the unit can gain champion points, false if the unit is capped or restricted. |

## Example

```lua
if CanUnitGainChampionPoints("player") then
    -- Logic to calculate champion XP
end

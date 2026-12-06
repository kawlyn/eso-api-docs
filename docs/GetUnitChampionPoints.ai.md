+++
title = "GetUnitChampionPoints"
api_version = "101051"
category = "General"
+++

# GetUnitChampionPoints

Returns the number of champion points for the specified unit.

## Signature

```lua
GetUnitChampionPoints(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the character. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| championPoints | integer | The number of champion points. |

## Example

```lua
local playerChampionPoints = GetUnitChampionPoints("player")

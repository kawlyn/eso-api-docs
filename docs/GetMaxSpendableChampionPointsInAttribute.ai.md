+++
title = "GetMaxSpendableChampionPointsInAttribute"
api_version = "101051"
category = "General"
+++

# GetMaxSpendableChampionPointsInAttribute

Returns the maximum number of champion points that can be spent in a specific attribute.

## Signature

```lua
GetMaxSpendableChampionPointsInAttribute()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
|  |  | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| maxSpendableChampionPointsInAttribute | integer | The maximum number of champion points that can be spent in a specific attribute. |

## Example

```lua
local MAX_CP_ALLOWED = GetMaxSpendableChampionPointsInAttribute() * GetNumChampionDisciplines()

+++
title = "GetChampionDisciplineType"
api_version = "101051"
category = "General"
+++

# GetChampionDisciplineType

Returns the type of the champion discipline associated with the specified ID.

## Signature

```lua
GetChampionDisciplineType(*integer* _disciplineId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| disciplineId | integer | The ID of the champion discipline to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| disciplineType | ChampionDisciplineType | The type of the champion discipline. |

## Example

```lua
local disciplineType = GetChampionDisciplineType(1)

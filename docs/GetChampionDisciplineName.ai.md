+++
title = "GetChampionDisciplineName"
api_version = "101051"
category = "General"
+++

# GetChampionDisciplineName

Returns the localized name of a champion discipline based on the provided discipline ID.

## Signature

```lua
GetChampionDisciplineName(*integer* _disciplineId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| disciplineId | integer | The ID of the champion discipline. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The localized name of the champion discipline. |

## Example

```lua
local currentDisciplineId = 1
local name = GetChampionDisciplineName(currentDisciplineId)

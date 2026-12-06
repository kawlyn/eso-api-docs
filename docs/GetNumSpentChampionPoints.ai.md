+++
title = "GetNumSpentChampionPoints"
api_version = "101051"
category = "General"
+++

# GetNumSpentChampionPoints

Returns the number of champion points spent in the specified discipline.

## Signature

```lua
GetNumSpentChampionPoints(*integer* _disciplineId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| disciplineId | integer | The ID of the champion discipline. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numSpentPoints | integer | The number of points spent in the discipline. |

## Example

```lua
local numSpent = GetNumSpentChampionPoints(disciplineId)

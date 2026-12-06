+++
title = "GetChampionDisciplineSelectedZoomedOutOverlay"
api_version = "101051"
category = "General"
+++

# GetChampionDisciplineSelectedZoomedOutOverlay

Returns the texture name for the selected zoomed-out overlay of a specific champion discipline.

## Signature

```lua
GetChampionDisciplineSelectedZoomedOutOverlay(*integer* _disciplineId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| disciplineId | integer | The ID of the champion discipline. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| texture | textureName | The texture name for the selected zoomed-out overlay. |

## Example

```lua
local texture = GetChampionDisciplineSelectedZoomedOutOverlay(123)

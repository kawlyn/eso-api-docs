+++
title = "GetChampionDisciplineZoomedOutBackground"
api_version = "101051"
category = "General"
+++

# GetChampionDisciplineZoomedOutBackground

Returns the texture name used for the background of a champion discipline when zoomed out.

## Signature

```lua
GetChampionDisciplineZoomedOutBackground(*integer* _disciplineId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| disciplineId | integer | The ID of the champion discipline. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| texture | textureName | The name of the background texture. |

## Example

```lua
local texture = GetChampionDisciplineZoomedOutBackground(1)

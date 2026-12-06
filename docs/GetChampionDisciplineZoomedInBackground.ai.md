+++
title = "GetChampionDisciplineZoomedInBackground"
api_version = "101051"
category = "General"
+++

# GetChampionDisciplineZoomedInBackground

Returns the texture name for the background of a champion discipline when zoomed in.

## Signature

```lua
GetChampionDisciplineZoomedInBackground(integer disciplineId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| disciplineId | integer | The ID of the champion discipline. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| texture | textureName | The texture name for the background when zoomed in. |

## Example

```lua
local texture = GetChampionDisciplineZoomedInBackground(1)

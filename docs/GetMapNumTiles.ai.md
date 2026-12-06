+++
title = "GetMapNumTiles"
api_version = "101051"
category = "General"
+++

# GetMapNumTiles

Returns the number of horizontal and vertical tiles for the current map.

## Signature

```lua
GetMapNumTiles()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numHorizontalTiles | integer | Number of horizontal tiles for the current map. |
| numVerticalTiles | integer | Number of vertical tiles for the current map. |

## Example

```lua
local numHorizontalTiles, numVerticalTiles = GetMapNumTiles()

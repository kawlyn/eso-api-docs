+++
title = "GetTreasureMapInfo"
api_version = "101051"
category = "General"
+++

# GetTreasureMapInfo

Returns the name and texture path for a specific treasure map index.

## Signature

```lua
GetTreasureMapInfo(luaindex treasureMapIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| treasureMapIndex | luaindex | The index of the treasure map. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the treasure map. |
| imagePath | textureName | The path to the texture image for the map. |

## Example

```lua
local name, imagePath = GetTreasureMapInfo(1)

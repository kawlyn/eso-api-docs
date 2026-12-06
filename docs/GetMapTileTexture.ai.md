+++
title = "GetMapTileTexture"
api_version = "101051"
category = "General"
+++

# GetMapTileTexture

Returns the filename of the texture for a specific map tile index.

## Signature

```lua
GetMapTileTexture(*luaindex* _tileIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tileIndex | luaindex | The index of the map tile. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tileFilename | string | The filename of the map tile texture. |

## Example

```lua
local texture = GetMapTileTexture(1)

+++
title = "AddSurface"
api_version = "101051"
category = "General"
+++

# AddSurface

Adds a surface to the control using the specified texture coordinates.

## Signature

```lua
AddSurface(number left, number right, number top, number bottom)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| left | number | The left coordinate of the texture surface. |
| right | number | The right coordinate of the texture surface. |
| top | number | The top coordinate of the texture surface. |
| bottom | number | The bottom coordinate of the texture surface. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| surfaceIndex | luaindex | The index of the added surface. |

## Example

```lua
local layerIndex = control:AddSurface(0, 1, 0, 1)

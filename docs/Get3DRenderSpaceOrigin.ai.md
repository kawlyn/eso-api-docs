+++
title = "Get3DRenderSpaceOrigin"
api_version = "101051"
category = "General"
+++

# Get3DRenderSpaceOrigin

Retrieves the X, Y, and Z coordinates of the 3D render space origin for a control.

## Signature

```lua
Get3DRenderSpaceOrigin()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| x | number | The X coordinate of the origin. |
| y | number | The Y coordinate of the origin. |
| z | number | The Z coordinate of the origin. |

## Example

```lua
local x, y, z = control:Get3DRenderSpaceOrigin()

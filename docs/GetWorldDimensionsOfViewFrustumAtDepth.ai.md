+++
title = "GetWorldDimensionsOfViewFrustumAtDepth"
api_version = "101051"
category = "General"
+++

# GetWorldDimensionsOfViewFrustumAtDepth

Returns the width and height of the view frustum at a specific depth from the camera in world units.

## Signature

```lua
GetWorldDimensionsOfViewFrustumAtDepth(*number* _depth_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| depth | number | The depth distance from the camera to calculate the frustum dimensions for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| frustumWidth | number | The width of the view frustum at the specified depth in world units. |
| frustumHeight | number | The height of the view frustum at the specified depth in world units. |

## Example

```lua
local width, height = GetWorldDimensionsOfViewFrustumAtDepth(distance)

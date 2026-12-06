+++
title = "ComputeDepthAtWhichWorldWidthRendersAsUIWidth"
api_version = "101051"
category = "General"
+++

# ComputeDepthAtWhichWorldWidthRendersAsUIWidth

Calculates the depth at which a specific world width will appear as a specific UI width.

## Signature

```lua
ComputeDepthAtWhichWorldWidthRendersAsUIWidth(*number* _worldWidth_, *number* _UIWidth_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| worldWidth | number | The world-space width to measure. |
| UIWidth | number | The UI-space width to match. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| depth | number | The depth at which the specified world width renders as the specified UI width. |

## Example

```lua
local depthFromCamera = ComputeDepthAtWhichWorldWidthRendersAsUIWidth(worldWidth, UIWidth)

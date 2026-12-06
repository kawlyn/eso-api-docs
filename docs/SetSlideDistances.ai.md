+++
title = "SetSlideDistances"
api_version = "101051"
category = "General"
+++

# SetSlideDistances

Sets the horizontal and vertical slide distances for an animation object.

## Signature

```lua
SetSlideDistances(number slideDistanceU, number slideDistanceV)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| slideDistanceU | number | The horizontal slide distance. |
| slideDistanceV | number | The vertical slide distance. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local distanceU = 0.5
local distanceV = 0.2
animation:SetSlideDistances(distanceU, distanceV)

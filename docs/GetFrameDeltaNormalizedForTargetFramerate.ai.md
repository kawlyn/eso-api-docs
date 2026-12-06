+++
title = "GetFrameDeltaNormalizedForTargetFramerate"
api_version = "101051"
category = "General"
+++

# GetFrameDeltaNormalizedForTargetFramerate

Calculates a normalized frame delta for a specific target framerate, used to scale movement or rotation speed.

## Signature

```lua
GetFrameDeltaNormalizedForTargetFramerate(number targetFramesPerSecond)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| targetFramesPerSecond | number | The target framerate for normalization. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| frameDeltaNormalizedForTargetFramerate | number | The normalized frame delta. |

## Example

```lua
local frameDelta = GetFrameDeltaNormalizedForTargetFramerate()
local magnitude = frameDelta * self.frictionInterpolationFactor * ZO_TRIBUTE_GAMEPAD_CURSOR_SPEED
dx = dx * magnitude
dy = -dy * magnitude

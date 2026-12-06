+++
title = "SetRotationValues"
api_version = "101051"
category = "General"
+++

# SetRotationValues

Sets the starting and ending rotation values for an animation.

## Signature

```lua
SetRotationValues(number startRadians, number endRadians)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| startRadians | number | The starting rotation in radians. |
| endRadians | number | The ending rotation in radians. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local textureRotationAnimation = PARTICLE_SYSTEM_MANAGER:GetAnimation(self.textureControl, DEFAULT_PLAYBACK_INFO, ANIMATION_TEXTUREROTATE, nil, DEFAULT_DURATION_S, DEFAULT_OFFSET_S)
textureRotationAnimation:SetRotationValues(startRotationRadians, endRotationRadians)

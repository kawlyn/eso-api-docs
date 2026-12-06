+++
title = "GetTextureLayerRevealAnimationWindowMovementDuration"
api_version = "101051"
category = "General"
+++

# GetTextureLayerRevealAnimationWindowMovementDuration

Returns the duration of the window movement animation for a texture layer reveal, in milliseconds.

## Signature

```lua
GetTextureLayerRevealAnimationWindowMovementDuration(*integer* _animationId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| animationId | integer | The ID of the texture layer reveal animation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| durationMS | integer | The duration of the window movement animation in milliseconds. |

## Example

```lua
local duration = GetTextureLayerRevealAnimationWindowMovementDuration(animationId)

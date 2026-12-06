+++
title = "GetTextureLayerRevealAnimationWindowEndPoints"
api_version = "101051"
category = "General"
+++

# GetTextureLayerRevealAnimationWindowEndPoints

Returns the normalized start and end window points for a texture layer reveal animation.

## Signature

```lua
GetTextureLayerRevealAnimationWindowEndPoints(*integer* _animationId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| animationId | integer | The ID of the texture layer reveal animation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| normalizedStartX | number | The normalized X coordinate of the start point. |
| normalizedStartY | number | The normalized Y coordinate of the start point. |
| normalizedStartRegistrationX | number | The normalized registration X coordinate of the start point. |
| normalizedStartRegistrationY | number | The normalized registration Y coordinate of the start point. |
| normalizedEndX | number | The normalized X coordinate of the end point. |
| normalizedEndY | number | The normalized Y coordinate of the end point. |
| normalizedEndRegistrationX | number | The normalized registration X coordinate of the end point. |
| normalizedEndRegistrationY | number | The normalized registration Y coordinate of the end point. |

## Example

```lua
local startX, startY, startRegX, startRegY, endX, endY, endRegX, endRegY = GetTextureLayerRevealAnimationWindowEndPoints(animationId)

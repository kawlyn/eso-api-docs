+++
title = "GetTextureLayerRevealAnimationWindowMovementOffset"
api_version = "101051"
category = "General"
+++

# GetTextureLayerRevealAnimationWindowMovementOffset

Returns the movement offset in milliseconds for a texture layer reveal animation.

## Signature

```lua
GetTextureLayerRevealAnimationWindowMovementOffset(*integer* _animationId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| animationId | integer | The ID of the texture layer reveal animation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| offsetMS | integer | The movement offset in milliseconds. |

## Example

```lua
local offset = GetTextureLayerRevealAnimationWindowMovementOffset(animationId)

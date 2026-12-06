+++
title = "SetFramerate"
api_version = "101051"
category = "General"
+++

# SetFramerate

Sets the playback speed of an animation in frames per second.

## Signature

```lua
SetFramerate(number framesPerSecond)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| framesPerSecond | number | Sets the playback speed of the animation in frames per second. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local anim = CreateSimpleAnimation(ANIMATION_TEXTURE, self)
anim:SetImageData(64, 1)
anim:SetFramerate(30)

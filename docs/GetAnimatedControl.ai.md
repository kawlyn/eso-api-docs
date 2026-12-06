+++
title = "GetAnimatedControl"
api_version = "101051"
category = "General"
+++

# GetAnimatedControl

Retrieves the control object associated with the animation.

## Signature

```lua
GetAnimatedControl()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| animatedControl | object | The control associated with the animation. |

## Example

```lua
local animatedControl = control:GetAnimatedControl()
animatedControl.backgroundTexture:SetDrawLayer(DL_CONTROLS)

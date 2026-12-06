+++
title = "SetAnimatedControl"
api_version = "101051"
category = "General"
+++

# SetAnimatedControl

Sets the control that an animation animates.

## Signature

```lua
SetAnimatedControl(*object* _animatedControl_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| animatedControl | object | The control to animate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
myAnimation:GetAnimation(1):SetAnimatedControl(myControl)

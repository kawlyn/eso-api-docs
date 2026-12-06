+++
title = "ApplyAllAnimationsToControl"
api_version = "101051"
category = "General"
+++

# ApplyAllAnimationsToControl

Applies all animations defined in the timeline to the specified control.

## Signature

```lua
timeline:ApplyAllAnimationsToControl(animatedControl)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| animatedControl | object | The control to which the animations are applied. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
timeline:ApplyAllAnimationsToControl(self.control)

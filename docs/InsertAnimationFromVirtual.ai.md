+++
title = "InsertAnimationFromVirtual"
api_version = "101051"
category = "General"
+++

# InsertAnimationFromVirtual

Inserts an animation from a virtual animation name into the specified control.

## Signature

```lua
InsertAnimationFromVirtual(*string* _animationVirtualName_, *object* _animatedControl_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| animationVirtualName | string | The virtual animation name to insert. |
| animatedControl | object | The control to apply the animation to. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| animation | object | The animation object created or retrieved. |

## Example

```lua
animation:InsertAnimationFromVirtual("UnwaveringBarAnimation", statusBar)

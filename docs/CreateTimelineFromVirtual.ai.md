+++
title = "CreateTimelineFromVirtual"
api_version = "101051"
category = "General"
+++

# CreateTimelineFromVirtual

Creates a timeline object from a virtual animation definition and applies it to a control.

## Signature

```lua
CreateTimelineFromVirtual(string timelineName, object animatedControl)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| timelineName | string | The name of the virtual animation definition to create. |
| animatedControl | object | The control to apply the animations to. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timeline | object | The created timeline object. |

## Example

```lua
self.buttonUpAnimation = ANIMATION_MANAGER:CreateTimelineFromVirtual("ZO_GamepadCurrencySelector_ButtonBumpUpAnimation", self.increase)

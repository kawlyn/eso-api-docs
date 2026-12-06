+++
title = "SetStartOffsetX"
api_version = "101051"
category = "General"
+++

# SetStartOffsetX

Sets the starting horizontal offset for an animation.

## Signature

```lua
SetStartOffsetX(layout_measurement startX)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| startX | layout_measurement | Sets the starting horizontal offset for the animation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local myAnimation = ...
myAnimation:SetStartOffsetX(0)

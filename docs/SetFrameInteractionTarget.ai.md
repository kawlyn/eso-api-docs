+++
title = "SetFrameInteractionTarget"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# SetFrameInteractionTarget

Sets the target point for frame interaction using normalized screen coordinates.

## Signature

```lua
SetFrameInteractionTarget(number normalizedScreenX, number normalizedScreenY)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| normalizedScreenX | number | The normalized X coordinate on the screen. |
| normalizedScreenY | number | The normalized Y coordinate on the screen. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetFrameInteractionTarget(0.5, 0.5)

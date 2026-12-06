+++
title = "SetDeltaOffsetX"
api_version = "101051"
category = "General"
+++

# SetDeltaOffsetX

Sets the horizontal offset for a translation animation based on a specified delta type.

## Signature

```lua
SetDeltaOffsetX(layout_measurement deltaX, TranslateAnimationDeltaType translateAnimationDeltaType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| deltaX | layout_measurement | The horizontal offset amount. |
| translateAnimationDeltaType | TranslateAnimationDeltaType | The type of delta to apply. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
translateAnimation:SetDeltaOffsetX(offsetX, TRANSLATE_ANIMATION_DELTA_TYPE_FROM_END)

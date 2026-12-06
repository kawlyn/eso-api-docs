+++
title = "SetDeltaOffsetY"
api_version = "101051"
category = "General"
+++

# SetDeltaOffsetY

Sets the vertical offset for a translation animation.

## Signature

```lua
SetDeltaOffsetY(layout_measurement deltaY, TranslateAnimationDeltaType translateAnimationDeltaType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| deltaY | layout_measurement | The vertical offset amount. |
| translateAnimationDeltaType | TranslateAnimationDeltaType | The type of delta calculation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
translateAnimation:SetDeltaOffsetY(offsetY, TRANSLATE_ANIMATION_DELTA_TYPE_FROM_END)

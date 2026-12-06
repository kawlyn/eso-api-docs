+++
title = "SetTranslateDeltas"
api_version = "101051"
category = "General"
+++

# SetTranslateDeltas

Sets the translation deltas for a translation animation.

## Signature

```lua
SetTranslateDeltas(layout_measurement deltaX, layout_measurement deltaY, [TranslateAnimationDeltaType translateAnimationDeltaType])
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| deltaX | layout_measurement | The horizontal translation amount. |
| deltaY | layout_measurement | The vertical translation amount. |
| translateAnimationDeltaType | TranslateAnimationDeltaType | The type of translation delta (optional). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local myAnimation = GetControl("MyControl", "MyAnimation")
myAnimation:SetTranslateDeltas(0, 100)

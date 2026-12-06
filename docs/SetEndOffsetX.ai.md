+++
title = "SetEndOffsetX"
api_version = "101051"
category = "General"
+++

# SetEndOffsetX

Sets the X-axis offset at the end of an animation.

## Signature

```lua
SetEndOffsetX(layout_measurement endX)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| endX | layout_measurement | The X-axis offset at the end of the animation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
self.progressionProgressNumberTranslateAnimation:SetEndOffsetX(playerXP / requiredXP * self.progressionProgressBarControl:GetWidth())

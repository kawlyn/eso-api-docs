+++
title = "SetStartOffsetY"
api_version = "101051"
category = "General"
+++

# SetStartOffsetY

Sets the starting Y offset for a translation animation.

## Signature

```lua
SetStartOffsetY(*layout_measurement* _startY_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| startY | layout_measurement | The vertical starting position of the animation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local translateDownAnimation = self.backBarSwapAnimation:GetAnimation(4)
translateDownAnimation:SetStartOffsetY(offsetY)
translateDownAnimation:SetEndOffsetY(0)

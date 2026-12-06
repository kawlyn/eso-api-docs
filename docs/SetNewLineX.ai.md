+++
title = "SetNewLineX"
api_version = "101051"
category = "General"
+++

# SetNewLineX

Sets the horizontal offset for the next line of text in a label.

## Signature

```lua
SetNewLineX(layout_measurement newLineX)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| newLineX | layout_measurement | The horizontal offset for the next line of text. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local bulletSpacingWidth = label:GetStringWidth(bulletSpacer)
label:SetNewLineX(bulletSpacingWidth)

+++
title = "AddHeaderLine"
api_version = "101051"
category = "General"
+++

# AddHeaderLine

Adds a header line to a tooltip with specified text, font, row, side, and color.

## Signature

```lua
AddHeaderLine(string text, string font, integer headerRow, [TooltipHeaderSide|#TooltipHeaderSide] headerSide, number r, number g, number b)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| text | string | The text to display. |
| font | string | The font to use. |
| headerRow | integer | The row index for the header. |
| headerSide | [TooltipHeaderSide|#TooltipHeaderSide] | The side of the tooltip (Left or Right). |
| r | number | The red color channel value. |
| g | number | The green color channel value. |
| b | number | The blue color channel value. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local r, g, b = ZO_TOOLTIP_DEFAULT_COLOR:UnpackRGB()
self.tooltip:AddHeaderLine("Header Text", "ZoFontWinH5", 1, THS_LEFT, r, g, b)

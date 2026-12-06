+++
title = "AddLine"
api_version = "101051"
category = "General"
+++

# AddLine

Adds a line of text to a tooltip or control.

## Signature

```lua
AddLine(*string* _text_, *string* _font_, *number* _r_, *number* _g_, *number* _b_, *[AnchorPosition|#AnchorPosition]* _lineAnchor_, *[ModifyTextType|#ModifyTextType]* _modifyTextType_, *[TextAlignment|#TextAlignment]* _textAlignment_, *bool* _setToFullSize_, *number* _minWidth_, *layout_measurement* _lineSpacing_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| text | string | The text to display on the line. |
| font | string | The font to use for the text. |
| r | number | The red color component (0.0 to 1.0). |
| g | number | The green color component (0.0 to 1.0). |
| b | number | The blue color component (0.0 to 1.0). |
| lineAnchor | [AnchorPosition|#AnchorPosition] | The anchor position for the line. |
| modifyTextType | [ModifyTextType|#ModifyTextType] | The type of text modification to apply. |
| textAlignment | [TextAlignment|#TextAlignment] | The alignment of the text. |
| setToFullSize | bool | Whether to set the line width to the full size. |
| minWidth | number | The minimum width of the line. |
| lineSpacing | layout_measurement | The spacing between lines. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local carriedText = "100 Gold"
local r, g, b = 1, 1, 1
InformationTooltip:AddLine(carriedText, "", r, g, b, RIGHT, MODIFY_TEXT_TYPE_NONE, TEXT_ALIGN_RIGHT, DONT_SET_TO_FULL_SIZE, TOOLTIP_LINE_WIDTH)

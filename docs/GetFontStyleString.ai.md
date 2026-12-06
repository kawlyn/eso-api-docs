+++
title = "GetFontStyleString"
api_version = "101051"
category = "General"
+++

# GetFontStyleString

Returns the string representation of a font style.

## Signature

```lua
GetFontStyleString([FontStyle|#FontStyle] fontStyle)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| fontStyle | [FontStyle|#FontStyle] | The font style to convert into a string. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| fontStyleString | string | The string representation of the font style, or an empty string if the style is invalid. |

## Example

```lua
local style = FONT_STYLE_BODY
local styleString = GetFontStyleString(style)
if styleString == "" then
    print("No style string")
else
    print("Style string: " .. styleString)
end

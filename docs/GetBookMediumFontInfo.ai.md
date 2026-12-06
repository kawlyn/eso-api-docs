+++
title = "GetBookMediumFontInfo"
api_version = "101051"
category = "General"
+++

# GetBookMediumFontInfo

Returns font information for a specific book medium, including names, sizes, styles, and colors, based on whether the interface is in gamepad or PC mode.

## Signature

```lua
GetBookMediumFontInfo(*integer* _mediumId_, *bool* _isGamepad_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| mediumId | integer | The ID of the book medium. |
| isGamepad | bool | Whether the interface is in gamepad mode. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| titleFontName | string | The name of the font used for the title. |
| titleFontSize | integer | The size of the title font. |
| titleFontStyle | [FontStyle|#FontStyle] | The style of the title font. |
| bodyFontName | string | The name of the font used for the body text. |
| bodyFontSize | integer | The size of the body font. |
| bodyFontStyle | [FontStyle|#FontStyle] | The style of the body font. |
| fontColorR | number | The red channel of the font color. |
| fontColorG | number | The green channel of the font color. |
| fontColorB | number | The blue channel of the font color. |
| fontColorA | number | The alpha channel of the font color. |
| fontStyleColorR | number | The red channel of the font style color. |
| fontStyleColorG | number | The green channel of the font style color. |
| fontStyleColorB | number | The blue channel of the font style color. |
| fontStyleColorA | number | The alpha channel of the font style color. |

## Example

```lua
local titleFontName, titleFontSize, titleFontStyle, bodyFontName, bodyFontSize, bodyFontStyle, r, g, b, a, styleR, styleG, styleB, styleA = GetBookMediumFontInfo(medium, isGamepad)

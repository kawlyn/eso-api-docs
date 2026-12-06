+++
title = "ConvertRGBToHSL"
api_version = "101051"
category = "General"
+++

# ConvertRGBToHSL

Converts RGB color values to HSL (Hue, Saturation, Lightness) values.

## Signature

```lua
ConvertRGBToHSL(number red, number green, number blue)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| red | number | The red component of the color. |
| green | number | The green component of the color. |
| blue | number | The blue component of the color. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hue | number | The hue component of the color. |
| saturation | number | The saturation component of the color. |
| lightness | number | The lightness component of the color. |

## Example

```lua
local r, g, b = 1.0, 0.5, 0.0
local h, s, l = ConvertRGBToHSL(r, g, b)

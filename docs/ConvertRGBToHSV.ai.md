+++
title = "ConvertRGBToHSV"
api_version = "101051"
category = "General"
+++

# ConvertRGBToHSV

Converts RGB color values to the HSV color space.

## Signature

```lua
ConvertRGBToHSV(*number* _red_, *number* _green_, *number* _blue_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| red | number | None |
| green | number | None |
| blue | number | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hue | number | None |
| saturation | number | None |
| value | number | None |

## Example

```lua
local hue, saturation, value = ConvertRGBToHSV(1.0, 0.0, 0.0)

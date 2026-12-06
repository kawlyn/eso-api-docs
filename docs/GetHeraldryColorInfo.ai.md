+++
title = "GetHeraldryColorInfo"
api_version = "101051"
category = "General"
+++

# GetHeraldryColorInfo

Retrieves information about a specific heraldry color, including its name, hue category, RGB values, and sort key.

## Signature

```lua
GetHeraldryColorInfo(luaindex colorIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| colorIndex | luaindex | The index of the heraldry color to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| colorName | string | The name of the color. |
| hueCategory | [DyeHueCategory|#DyeHueCategory] | The category of the color. |
| r | number | The red component of the color. |
| g | number | The green component of the color. |
| b | number | The blue component of the color. |
| sortKey | integer | The sort key for the color. |

## Example

```lua
local numColors = GetNumHeraldryColors()
for i = 1, numColors do
    local colorName, hueCategory, r, g, b, sortKey = GetHeraldryColorInfo(i)
    print(colorName, r, g, b)
end

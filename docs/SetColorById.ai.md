+++
title = "SetColorById"
api_version = "101051"
category = "General"
+++

# SetColorById

Sets the color of a buffer object using an ID and RGB values.

## Signature

```lua
SetColorById(*integer* _colorId_, *number* _r_, *number* _g_, *number* _b_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| colorId | integer | The ID of the color to set. |
| r | number | The red component value. |
| g | number | The green component value. |
| b | number | The blue component value. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local buffer = GetControl("MyWindow", "MyBuffer")
buffer:SetColorById(categoryId, red, green, blue)

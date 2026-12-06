+++
title = "SetColorAsRGB"
api_version = "101051"
category = "General"
+++

# SetColorAsRGB

Sets the color of a control using Red, Green, and Blue values.

## Signature

```lua
SetColorAsRGB(*number* _red_, *number* _green_, *number* _blue_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| red | number | The Red component of the color. |
| green | number | The Green component of the color. |
| blue | number | The Blue component of the color. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local colorControl = GetControl("MyControl", "MyColorControl")
colorControl:SetColorAsRGB(255, 0, 0)

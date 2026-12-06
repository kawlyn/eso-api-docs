+++
title = "SetClampedToScreenInsets"
api_version = "101051"
category = "General"
+++

# SetClampedToScreenInsets

Sets the screen inset values for a control, defining the distance from the screen edges.

## Signature

```lua
SetClampedToScreenInsets(number left, number top, number right, number bottom)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| left | number | The inset distance from the left edge of the screen. |
| top | number | The inset distance from the top edge of the screen. |
| right | number | The inset distance from the right edge of the screen. |
| bottom | number | The inset distance from the bottom edge of the screen. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local control = self.control
local activeViewer = TRIBUTE:GetActiveViewer()
if activeViewer and activeViewer:IsKeybindStripVisible() then
    control:SetClampedToScreenInsets(0, 0, 0, ZO_KEYBIND_STRIP_GAMEPAD_VISUAL_HEIGHT)
else
    control:SetClampedToScreenInsets(0, 0, 0, 0)
end

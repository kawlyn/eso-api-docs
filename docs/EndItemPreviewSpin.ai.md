+++
title = "EndItemPreviewSpin"
api_version = "101051"
category = "General"
+++

# EndItemPreviewSpin

Stops the spinning animation of an item preview.

## Signature

```lua
EndItemPreviewSpin()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
function(control, button)
    if button == MOUSE_BUTTON_INDEX_LEFT then
        if control.isRotating then
            control.isRotating = false
            EndItemPreviewSpin()
        end
    end
end

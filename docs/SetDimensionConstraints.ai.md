+++
title = "SetDimensionConstraints"
api_version = "101051"
category = "General"
+++

# SetDimensionConstraints

Sets the minimum and maximum width and height for a control.

## Signature

```lua
SetDimensionConstraints(layout_measurement minWidth, layout_measurement minHeight, layout_measurement maxWidth, layout_measurement maxHeight)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| minWidth | layout_measurement | The minimum width of the control. |
| minHeight | layout_measurement | The minimum height of the control. |
| maxWidth | layout_measurement | The maximum width of the control. |
| maxHeight | layout_measurement | The maximum height of the control. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
additionalInfoLabel:SetDimensionConstraints(MIN_WIDTH, AUTO_SIZE, MAX_WIDTH, AUTO_SIZE)

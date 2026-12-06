+++
title = "SetResizeToFitPadding"
api_version = "101051"
category = "General"
+++

# SetResizeToFitPadding

Sets the horizontal and vertical padding for a control to resize to fit its content.

## Signature

```lua
SetResizeToFitPadding(layout_measurement width, layout_measurement height)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| width | layout_measurement | The horizontal padding. |
| height | layout_measurement | The vertical padding. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
control:SetResizeToFitPadding(0, 0)

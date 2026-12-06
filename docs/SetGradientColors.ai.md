+++
title = "SetGradientColors"
api_version = "101051"
category = "General"
+++

# SetGradientColors

Sets the gradient colors for a control texture or bar.

## Signature

```lua
SetGradientColors(*[ControlOrientation|#ControlOrientation]* _orientation_, *number* _startR_, *number* _startG_, *number* _startB_, *number* _startA_, *number* _endR_, *number* _endG_, *number* _endB_, *number* _endA_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| orientation | ControlOrientation | The orientation of the gradient. |
| startR | number | The red component of the start color. |
| startG | number | The green component of the start color. |
| startB | number | The blue component of the start color. |
| startA | number | The alpha component of the start color. |
| endR | number | The red component of the end color. |
| endG | number | The green component of the end color. |
| endB | number | The blue component of the end color. |
| endA | number | The alpha component of the end color. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
texture:SetGradientColors(ORIENTATION_VERTICAL, 0, 0, 0, 1, 1, 1, 1, 1)

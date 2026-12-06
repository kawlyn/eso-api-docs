+++
title = "SetColorValues"
api_version = "101051"
category = "General"
+++

# SetColorValues

Sets the start and end color values for a color animation.

## Signature

```lua
SetColorValues(*number* _startR_, *number* _startG_, *number* _startB_, *number* _startA_, *number* _endR_, *number* _endG_, *number* _endB_, *number* _endA_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| startR | number | The red value for the start color. |
| startG | number | The green value for the start color. |
| startB | number | The blue value for the start color. |
| startA | number | The alpha value for the start color. |
| endR | number | The red value for the end color. |
| endG | number | The green value for the end color. |
| endB | number | The blue value for the end color. |
| endA | number | The alpha value for the end color. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
colorAnimation:SetColorValues(parameters["StartColorR"], parameters["StartColorG"], parameters["StartColorB"], 1, parameters["EndColorR"], parameters["StartColorG"], parameters["StartColorB"], 1)

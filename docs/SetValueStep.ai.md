+++
title = "SetValueStep"
api_version = "101051"
category = "General"
+++

# SetValueStep

Sets the increment step for a slider control.

## Signature

```lua
SetValueStep(number step)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| step | number | The increment step value for the slider. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local slider = GetControl("MySlider")
local stepValue = 1
slider:SetValueStep(stepValue)

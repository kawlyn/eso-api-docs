+++
title = "GetValueStep"
api_version = "101051"
category = "General"
+++

# GetValueStep

Returns the step value used to increment or decrement the slider.

## Signature

```lua
GetValueStep()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| step | number | The step value used to increment or decrement the slider. |

## Example

```lua
local step = self.slider:GetValueStep()
local newValue = self.slider:GetValue() + step

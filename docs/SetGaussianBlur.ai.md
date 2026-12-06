+++
title = "SetGaussianBlur"
api_version = "101051"
category = "General"
+++

# SetGaussianBlur

Sets the Gaussian blur kernel size and blur factor for a control.

## Signature

```lua
SetGaussianBlur(integer kernelSize, number factor)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| kernelSize | integer | The size of the Gaussian blur kernel. |
| factor | number | The blur factor to apply. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local control = GetControl(...)
control:SetGaussianBlur(5, 0.5)

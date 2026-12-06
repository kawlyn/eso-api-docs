+++
title = "GetGaussianBlur"
api_version = "101051"
category = "General"
+++

# GetGaussianBlur

Retrieves the current Gaussian blur kernel size and factor for a control.

## Signature

```lua
GetGaussianBlur()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| kernelSize | integer | The current Gaussian blur kernel size. |
| factor | number | The current Gaussian blur factor. |

## Example

```lua
local kernelSize, blurFactor = control:GetGaussianBlur()

+++
title = "SetRadialBlur"
api_version = "101051"
category = "General"
+++

# SetRadialBlur

Sets the radial blur parameters for a control.

## Signature

```lua
SetRadialBlur(number originX, number originY, integer numSamples, number blurRadius, number offsetRadius)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| originX | number | The X coordinate of the blur center. |
| originY | number | The Y coordinate of the blur center. |
| numSamples | integer | The number of samples for the blur effect. |
| blurRadius | number | The radius of the blur. |
| offsetRadius | number | The offset radius for the blur. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local control = ...
local originX = 0.5
local originY = 0.5
local numSamples = 10
local blurRadius = 0.1
local offsetRadius = 0.0
control:SetRadialBlur(originX, originY, numSamples, blurRadius, offsetRadius)

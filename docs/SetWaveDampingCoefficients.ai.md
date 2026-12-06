+++
title = "SetWaveDampingCoefficients"
api_version = "101051"
category = "General"
+++

# SetWaveDampingCoefficients

Sets the damping coefficients for a wave shader effect.

## Signature

```lua
SetWaveDampingCoefficients(number minX, number maxX, number minY, number maxY)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| minX | number | Left damping coefficient. |
| maxX | number | Right damping coefficient. |
| minY | number | Top damping coefficient. |
| maxY | number | Bottom damping coefficient. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
self.flag:SetWaveDampingCoefficients(0, 0, 1.25, 0)

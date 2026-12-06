+++
title = "SetWaveBounds"
api_version = "101051"
category = "General"
+++

# SetWaveBounds

Sets the minimum and maximum X and Y coordinates for the wave shader effect on a control.

## Signature

```lua
SetWaveBounds(number minX, number maxX, number minY, number maxY)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| minX | number | Minimum X coordinate for the wave bounds. |
| maxX | number | Maximum X coordinate for the wave bounds. |
| minY | number | Minimum Y coordinate for the wave bounds. |
| maxY | number | Maximum Y coordinate for the wave bounds. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
self.flag:SetWaveBounds(0.125, 0.125, 0, 0)

+++
title = "SetWave"
api_version = "101051"
category = "General"
+++

# SetWave

Sets the wave shader effect parameters for a control.

## Signature

```lua
SetWave(*number* _angleRadians_, *number* _frequency_, *number* _speed_, *number* _offset_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| angleRadians | number | The angle of the wave in radians. |
| frequency | number | The frequency of the wave. |
| speed | number | The speed of the wave. |
| offset | number | The offset of the wave. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
self.flag:SetWave(0.1, 1, 10.77, 0.5)

+++
title = "SetWaveOffset"
api_version = "101051"
category = "General"
+++

# SetWaveOffset

Sets the wave offset for a control's animation or particle effect.

## Signature

```lua
SetWaveOffset(number offset)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| offset | number | The offset value to apply to the wave animation or particle effect. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local offset = ((nextAnimationOffset % 10) + 1) / 10
control:SetWaveOffset(offset * 20)

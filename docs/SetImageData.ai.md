+++
title = "SetImageData"
api_version = "101051"
category = "General"
+++

# SetImageData

Sets the number of cells wide and high for a texture animation.

## Signature

```lua
SetImageData(*integer* _aNumCellsWide_, *integer* _aNumCellsHigh_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| aNumCellsWide | integer | Number of cells wide in the texture grid. |
| aNumCellsHigh | integer | Number of cells high in the texture grid. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local animation = PARTICLE_SYSTEM_MANAGER:GetAnimation(control, info, ANIMATION_TEXTURE, nil, 1.0, 0)
animation:SetImageData(4, 4)

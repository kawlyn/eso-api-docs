+++
title = "GetAntiquityCategoryGamepadIcon"
api_version = "101051"
category = "General"
+++

# GetAntiquityCategoryGamepadIcon

Returns the texture name for the gamepad icon of a specific antiquity category.

## Signature

```lua
GetAntiquityCategoryGamepadIcon(*integer* _antiquityCategoryId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityCategoryId | integer | The ID of the antiquity category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| gamepadIcon | textureName | The texture name for the gamepad icon. |

## Example

```lua
local icon = GetAntiquityCategoryGamepadIcon(antiquityCategoryId)
self:SetGamepadIcon(icon)

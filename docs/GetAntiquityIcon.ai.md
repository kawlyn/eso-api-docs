+++
title = "GetAntiquityIcon"
api_version = "101051"
category = "General"
+++

# GetAntiquityIcon

Retrieves the icon file index for a specific antiquity.

## Signature

```lua
GetAntiquityIcon(*integer* _antiquityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The ID of the antiquity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| iconFileIndex | textureName | The icon file index for the antiquity. |

## Example

```lua
local icon = GetAntiquityIcon(antiquityId)
texture:SetTexture(icon)

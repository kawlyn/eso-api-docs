+++
title = "GetAntiquityLeadIcon"
api_version = "101051"
category = "General"
+++

# GetAntiquityLeadIcon

Returns the icon texture for an antiquity lead.

## Signature

```lua
GetAntiquityLeadIcon()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| leadIcon | textureName | The icon texture for an antiquity lead. |

## Example

```lua
local icon = GetAntiquityLeadIcon()
textureControl:SetTexture(icon)

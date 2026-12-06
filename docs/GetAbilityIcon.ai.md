+++
title = "GetAbilityIcon"
api_version = "101051"
category = "General"
+++

# GetAbilityIcon

Returns the file path of the icon for the ability with the specified ID.

## Signature

```lua
GetAbilityIcon(*integer* _abilityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability to retrieve the icon for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | textureName | The file path of the ability's icon. |

## Example

```lua
local iconTextureFile = GetAbilityIcon(abilityId)
control:SetTexture(iconTextureFile)

+++
title = "GetOutfitStyleWeaponModelType"
api_version = "101051"
category = "General"
+++

# GetOutfitStyleWeaponModelType

Returns the weapon model type for a given outfit style ID.

## Signature

```lua
GetOutfitStyleWeaponModelType(integer outfitStyleId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| outfitStyleId | integer | The ID of the outfit style. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| weaponModelType | [WeaponModelType] | The weapon model type for the outfit style. |

## Example

```lua
local weaponModelType = GetOutfitStyleWeaponModelType(styleId)

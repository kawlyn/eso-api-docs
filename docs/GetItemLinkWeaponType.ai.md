+++
title = "GetItemLinkWeaponType"
api_version = "101051"
category = "General"
+++

# GetItemLinkWeaponType

Extracts the weapon type from an item link string.

## Signature

```lua
GetItemLinkWeaponType(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link string to inspect. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| weaponType | WeaponType | The weapon type of the item. |

## Example

```lua
local weaponType = GetItemLinkWeaponType(itemLink)
local category = WEAPON_TYPE_TO_CATEGORY_MAP[weaponType]
internalassert(category)

+++
title = "GetItemLinkWeaponPower"
api_version = "101051"
category = "General"
+++

# GetItemLinkWeaponPower

Retrieves the weapon power value from an item link string.

## Signature

```lua
GetItemLinkWeaponPower(*string* _itemLink_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link string to inspect. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| weaponPower | integer | The weapon power value of the item. |

## Example

```lua
local weaponPower = GetItemLinkWeaponPower(itemLink)
if(weaponPower > 0) then
    -- Display weapon power
end

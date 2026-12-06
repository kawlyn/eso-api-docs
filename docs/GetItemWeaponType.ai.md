+++
title = "GetItemWeaponType"
api_version = "101051"
category = "General"
+++

# GetItemWeaponType

Returns the weapon type of the item in the specified bag and slot index.

## Signature

```lua
GetItemWeaponType(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| weaponType | [WeaponType|#WeaponType] | The weapon type of the item. |

## Example

```lua
local weaponType = GetItemWeaponType(itemData.bagId, itemData.slotIndex)
if weaponType == WEAPONTYPE_SHIELD then
    itemType = ITEMTYPE_ARMOR
end

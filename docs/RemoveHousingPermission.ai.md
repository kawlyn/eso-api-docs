+++
title = "RemoveHousingPermission"
api_version = "101051"
category = "General"
+++

# RemoveHousingPermission

Removes a specific permission entry from a house, optionally applying the removal to all houses.

## Signature

```lua
RemoveHousingPermission(integer houseId, [HousePermissionUserGroup|#HousePermissionUserGroup] permissionCategory, luaindex index, bool removeFromAllHouses)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| houseId | integer | The ID of the house. |
| permissionCategory | [HousePermissionUserGroup|#HousePermissionUserGroup] | The user group type for the permission. |
| index | luaindex | The index of the permission entry to remove. |
| removeFromAllHouses | bool | If true, removes the permission from all houses; otherwise, removes it from the specific house. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local houseId = 12345
local permissionCategory = HOUSE_PERMISSION_USER_GROUP.GUEST
local index = 1
local removeFromAllHouses = true
RemoveHousingPermission(houseId, permissionCategory, index, removeFromAllHouses)

+++
title = "IsHousingPermissionMarkedForDelete"
api_version = "101051"
category = "General"
+++

# IsHousingPermissionMarkedForDelete

Checks if a specific housing permission setting is marked for deletion.

## Signature

```lua
IsHousingPermissionMarkedForDelete(*integer* _houseId_, *[HousePermissionUserGroup|#HousePermissionUserGroup]* _permissionCategory_, *luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| houseId | integer | The ID of the house. |
| permissionCategory | [HousePermissionUserGroup|#HousePermissionUserGroup] | The category of the permission user group. |
| index | luaindex | The index of the permission setting. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isMarkedForDelete | bool | True if the permission is marked for deletion, false otherwise. |

## Example

```lua
local houseId = 12345
local permissionCategory = HOUSE_PERMISSION_USER_GROUP_GENERAL
local index = 1
local isMarkedForDelete = IsHousingPermissionMarkedForDelete(houseId, permissionCategory, index)
if not isMarkedForDelete then
    -- Logic to handle active permission
end

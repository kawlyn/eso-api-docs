+++
title = "DoesHousingUserGroupHaveAccess"
api_version = "101051"
category = "Group & Instance"
+++

# DoesHousingUserGroupHaveAccess

Checks if a specific user group has access to a house at a given index.

## Signature

```lua
DoesHousingUserGroupHaveAccess(*integer* _houseId_, *[HousePermissionUserGroup|#HousePermissionUserGroup]* _permissionCategory_, *luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| houseId | integer | The ID of the house. |
| permissionCategory | [HousePermissionUserGroup|#HousePermissionUserGroup] | The user group to check. |
| index | luaindex | The index of the permission setting. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasAccess | bool | True if the user group has access, false otherwise. |

## Example

```lua
local hasAccess = DoesHousingUserGroupHaveAccess(houseId, HOUSE_PERMISSION_USER_GROUP_GENERAL, 1)

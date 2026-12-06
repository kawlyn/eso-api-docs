+++
title = "GetHousingUserGroupDisplayName"
api_version = "101051"
category = "Group & Instance"
+++

# GetHousingUserGroupDisplayName

Retrieves the display name of a specific user group permission setting for a house.

## Signature

```lua
GetHousingUserGroupDisplayName(*integer* _houseId_, *[HousePermissionUserGroup|#HousePermissionUserGroup]* _permissionCategory_, *luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| houseId | integer | The ID of the house. |
| permissionCategory | [HousePermissionUserGroup|#HousePermissionUserGroup] | The user group to query. |
| index | luaindex | The index of the permission setting. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the permission setting. |

## Example

```lua
local displayName = GetHousingUserGroupDisplayName(houseId, permissionCategory, index)

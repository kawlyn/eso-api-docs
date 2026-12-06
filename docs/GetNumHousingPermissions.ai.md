+++
title = "GetNumHousingPermissions"
api_version = "101051"
category = "General"
+++

# GetNumHousingPermissions

Returns the number of permissions for a specific user group within a house.

## Signature

```lua
GetNumHousingPermissions(integer houseId, [HousePermissionUserGroup|#HousePermissionUserGroup] permissionCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| houseId | integer | The ID of the house. |
| permissionCategory | [HousePermissionUserGroup|#HousePermissionUserGroup] | The user group to query (e.g., individual or guild). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numPermissions | integer | The number of permissions. |

## Example

```lua
local numPermissions = GetNumHousingPermissions(houseId, HOUSE_PERMISSION_USER_GROUP_INDIVIDUAL)

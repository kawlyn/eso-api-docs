+++
title = "AddHousingPermission"
api_version = "101051"
category = "General"
+++

# AddHousingPermission

Adds a permission setting to a specific house or applies it to all houses.

## Signature

```lua
AddHousingPermission(integer houseId, [HousePermissionUserGroup|#HousePermissionUserGroup] permissionCategory, bool grantAccess, [HousePermissionPresetSetting|#HousePermissionPresetSetting] preset, bool addToAllHouses, string targetName)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| houseId | integer | The ID of the house to modify. |
| permissionCategory | [HousePermissionUserGroup|#HousePermissionUserGroup] | The user group for the permission setting. |
| grantAccess | bool | Whether to grant access (true) or revoke access (false). |
| preset | [HousePermissionPresetSetting|#HousePermissionPresetSetting] | The specific permission preset setting to apply. |
| addToAllHouses | bool | Whether to apply the setting to all houses. |
| targetName | string | The name of the target user or group. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local houseId = 12345
local userGroup = HOUSE_PERMISSION_USER_GROUP_GENERAL
local grantAccess = true
local preset = HOUSE_PERMISSION_PRESET_SETTING_DEFAULT
local addToAllHouses = false
local targetName = "PlayerName"

AddHousingPermission(houseId, userGroup, grantAccess, preset, addToAllHouses, targetName)

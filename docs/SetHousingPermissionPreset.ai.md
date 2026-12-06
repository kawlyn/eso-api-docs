+++
title = "SetHousingPermissionPreset"
api_version = "101051"
category = "General"
+++

# SetHousingPermissionPreset

Applies a specific permission preset to a house or all houses.

## Signature

```lua
SetHousingPermissionPreset(integer houseId, HousePermissionUserGroup permissionCategory, luaindex index, HousePermissionPresetSetting preset, bool setForAllHouses)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| houseId | integer | The ID of the house to modify. |
| permissionCategory | [HousePermissionUserGroup|#HousePermissionUserGroup] | The user group category for the permission. |
| index | luaindex | The index of the permission setting. |
| preset | [HousePermissionPresetSetting|#HousePermissionPresetSetting] | The preset setting to apply. |
| setForAllHouses | bool | True to apply the setting to all houses, false to apply only to the specified house. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local houseId = 12345
local permissionCategory = HOUSE_PERMISSION_USER_GROUP.GUEST
local index = 1
local preset = HOUSE_PERMISSION_PRESET_SETTING.ALLOW
local setForAllHouses = true
SetHousingPermissionPreset(houseId, permissionCategory, index, preset, setForAllHouses)

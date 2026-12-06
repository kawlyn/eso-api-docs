+++
title = "GetHousingPermissionPresetType"
api_version = "101051"
category = "General"
+++

# GetHousingPermissionPresetType

Retrieves the preset setting type for a specific permission category and index within a house.

## Signature

```lua
GetHousingPermissionPresetType(integer houseId, [HousePermissionUserGroup|#HousePermissionUserGroup] permissionCategory, luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| houseId | integer | None |
| permissionCategory | [HousePermissionUserGroup|#HousePermissionUserGroup] | None |
| index | luaindex | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| preset | [HousePermissionPresetSetting|#HousePermissionPresetSetting] | None |

## Example

```lua
local presetIndex = GetHousingPermissionPresetType(houseId, userGroup, index)

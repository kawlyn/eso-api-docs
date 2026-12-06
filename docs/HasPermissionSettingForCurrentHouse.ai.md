+++
title = "HasPermissionSettingForCurrentHouse"
api_version = "101051"
category = "General"
+++

# HasPermissionSettingForCurrentHouse

Checks if the player has a specific permission setting for the house they are currently in.

## Signature

```lua
HasPermissionSettingForCurrentHouse(*[HousePermissionSetting|#HousePermissionSetting]* _setting_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| setting | #HousePermissionSetting | The specific permission setting to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasSetting | bool | True if the player has the permission setting for the current house, false otherwise. |

## Example

```lua
local currentHasInteractPermission = HasPermissionSettingForCurrentHouse(HOUSE_PERMISSION_SETTING_USE_INTERACTABLE_FIXTURES)

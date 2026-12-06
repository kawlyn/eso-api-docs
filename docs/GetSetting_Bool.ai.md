+++
title = "GetSetting_Bool"
api_version = "101051"
category = "General"
+++

# GetSetting_Bool

Retrieves a boolean value for a specific setting within a given system.

## Signature

```lua
GetSetting_Bool(*[SettingSystemType|#SettingSystemType]* _system_, *integer* _settingId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| system | SettingSystemType | The setting system type. |
| settingId | integer | The ID of the specific setting. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| value | bool | The boolean value of the setting. |

## Example

```lua
local isEnabled = GetSetting_Bool(SETTING_TYPE_TUTORIAL, TUTORIAL_ENABLED_SETTING_ID)

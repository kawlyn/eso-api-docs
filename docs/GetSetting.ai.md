+++
title = "GetSetting"
api_version = "101051"
category = "General"
+++

# GetSetting

Retrieves a setting value as a string based on the specified system type and setting ID.

## Signature

```lua
GetSetting(*[SettingSystemType|#SettingSystemType]* _system_, *integer* _settingId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| system | SettingSystemType | The type of setting system to query. |
| settingId | integer | The ID of the specific setting to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| value | string | The value of the setting as a string. |

## Example

```lua
local fullscreenSetting = tonumber(GetSetting(SETTING_TYPE_GRAPHICS, GRAPHICS_SETTING_FULLSCREEN))

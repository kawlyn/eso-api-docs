+++
title = "DoesPlatformSupportGraphicSetting"
api_version = "101051"
category = "General"
+++

# DoesPlatformSupportGraphicSetting

Checks if the current platform supports a specific graphics setting.

## Signature

```lua
DoesPlatformSupportGraphicSetting(*integer* _settingId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| settingId | integer | The ID of the graphics setting to check for platform support. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isSettingSupported | bool | True if the platform supports the setting, false otherwise. |

## Example

```lua
local exists = DoesPlatformSupportGraphicSetting(GRAPHICS_SETTING_GRAPHICS_MODE_PS5)

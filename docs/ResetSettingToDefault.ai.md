+++
title = "ResetSettingToDefault"
api_version = "101051"
category = "General"
+++

# ResetSettingToDefault

Resets a specific setting to its default value within the specified system.

## Signature

```lua
ResetSettingToDefault(*[SettingSystemType|#SettingSystemType]* _system_, *integer* _settingId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| system | [SettingSystemType|#SettingSystemType] | The system type containing the setting to reset. |
| settingId | integer | The unique identifier of the setting to reset. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ResetSettingToDefault(SETTING_TYPE_GRAPHICS, GRAPHICS_SETTING_GAMMA_ADJUSTMENT)

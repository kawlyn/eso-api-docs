+++
title = "SetSetting"
api_version = "101051"
category = "General"
+++

# SetSetting

Saves a setting value for a specific system and ID.

## Signature

```lua
SetSetting(*[SettingSystemType|#SettingSystemType]* _system_, *integer* _settingId_, *string* _value_, *[SetOptions|#SetOptions]* _setOptions_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| system | [SettingSystemType|#SettingSystemType] | The setting system type. |
| settingId | integer | The unique identifier for the setting. |
| value | string | The new value to set. |
| setOptions | [SetOptions|#SetOptions] | Options for the setting operation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetSetting(SETTING_TYPE_UI, UI_SETTING_CUSTOM_SCALE, "1.5")

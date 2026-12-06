+++
title = "IsDeferredSettingLoaded"
api_version = "101051"
category = "General"
+++

# IsDeferredSettingLoaded

Checks whether a specific deferred setting has been loaded.

## Signature

```lua
IsDeferredSettingLoaded(*[SettingSystemType|#SettingSystemType]* _system_, *integer* _settingId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| system | SettingSystemType | The type of setting system. |
| settingId | integer | The unique identifier for the setting. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isLoaded | bool | True if the setting is loaded, false otherwise. |

## Example

```lua
if IsDeferredSettingLoaded(SETTING_TYPE_ACCOUNT, ACCOUNT_SETTING_ACCOUNT_EMAIL) then
    print("Deferred setting is loaded")
end

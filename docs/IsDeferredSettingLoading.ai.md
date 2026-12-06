+++
title = "IsDeferredSettingLoading"
api_version = "101051"
category = "General"
+++

# IsDeferredSettingLoading

Checks whether a specific deferred setting is currently loading.

## Signature

```lua
IsDeferredSettingLoading(*[SettingSystemType|#SettingSystemType]* _system_, *integer* _settingId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| system | SettingSystemType | The system type of the setting. |
| settingId | integer | The ID of the setting. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isLoaded | bool | True if the setting is currently loading, false otherwise. |

## Example

```lua
if IsDeferredSettingLoading(SETTING_SYSTEM, 12345) then
    -- Logic for when the setting is loading
end

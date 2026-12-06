+++
title = "IsSettingDeferred"
api_version = "101051"
category = "General"
+++

# IsSettingDeferred

Checks whether a specific setting is deferred for loading.

## Signature

```lua
IsSettingDeferred(*[SettingSystemType|#SettingSystemType]* _system_, *integer* _settingId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| system | SettingSystemType | The setting system type. |
| settingId | integer | The ID of the setting. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isDeferred | bool | True if the setting is deferred, false otherwise. |

## Example

```lua
if IsSettingDeferred(systemType, settingId) then
    -- Handle deferred setting
end

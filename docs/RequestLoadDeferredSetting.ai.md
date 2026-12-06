+++
title = "RequestLoadDeferredSetting"
api_version = "101051"
category = "General"
+++

# RequestLoadDeferredSetting

Triggers the loading of a deferred setting for a specific system and setting ID.

## Signature

```lua
RequestLoadDeferredSetting(system, settingId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| system | SettingSystemType | The type of setting system. |
| settingId | integer | The ID of the setting. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
if IsSettingDeferred(data.system, data.settingId) then
    RequestLoadDeferredSetting(data.system, data.settingId)
end

+++
title = "GetPlatformServiceType"
api_version = "101051"
category = "General"
+++

# GetPlatformServiceType

Returns the type of platform service currently running.

## Signature

```lua
GetPlatformServiceType()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| platformServiceType | PlatformServiceType | The type of platform service currently running. |

## Example

```lua
local g_serviceType = GetPlatformServiceType()
if g_serviceType == PLATFORM_SERVICE_TYPE_DMM then
    -- TODO DMM: Temp change
end

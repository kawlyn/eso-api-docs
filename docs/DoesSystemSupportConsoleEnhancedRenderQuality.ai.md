+++
title = "DoesSystemSupportConsoleEnhancedRenderQuality"
api_version = "101051"
category = "General"
+++

# DoesSystemSupportConsoleEnhancedRenderQuality

Checks if the system supports a specific console enhanced render quality setting.

## Signature

```lua
DoesSystemSupportConsoleEnhancedRenderQuality(*[ConsoleEnhancedRenderQuality|#ConsoleEnhancedRenderQuality]* _consoleEnhancedRenderQuality_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| consoleEnhancedRenderQuality | ConsoleEnhancedRenderQuality | The console enhanced render quality setting to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasSupport | bool | True if the system supports the setting, false otherwise. |

## Example

```lua
local settingValue = CONSOLE_ENHANCED_RENDER_QUALITY_ITERATION_BEGIN
if DoesSystemSupportConsoleEnhancedRenderQuality(settingValue) then
    print("Setting is supported")
end

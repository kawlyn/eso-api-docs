+++
title = "ShouldWarnConsoleAddOnMemoryLimit"
api_version = "101051"
category = "General"
+++

# ShouldWarnConsoleAddOnMemoryLimit

Returns a boolean indicating whether a warning should be shown for console addon memory limits.

## Signature

```lua
ShouldWarnConsoleAddOnMemoryLimit()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| warnConsoleAddOnMemoryLimit | bool | Indicates whether a warning should be shown for console addon memory limits. |

## Example

```lua
if ShouldWarnConsoleAddOnMemoryLimit() then
    -- Show warning
end

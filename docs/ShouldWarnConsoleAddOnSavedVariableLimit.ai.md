+++
title = "ShouldWarnConsoleAddOnSavedVariableLimit"
api_version = "101051"
category = "General"
+++

# ShouldWarnConsoleAddOnSavedVariableLimit

Checks whether to warn the user about the console add-on saved variable limit.

## Signature

```lua
ShouldWarnConsoleAddOnSavedVariableLimit()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| warnConsoleAddOnSavedVariableLimit | bool | Returns `true` if a warning should be displayed, otherwise `false`. |

## Example

```lua
if ShouldWarnConsoleAddOnSavedVariableLimit() then
    table.insert(self.list,
    {
        dataType = NOTIFICATIONS_ALERT_DATA,
        notificationType = NOTIFICATION_TYPE_CONSOLE_ADDON_SAVED_VARIABLES_LIMIT_REACHED,
    })
end

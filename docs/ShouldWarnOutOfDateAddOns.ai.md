+++
title = "ShouldWarnOutOfDateAddOns"
api_version = "101051"
category = "General"
+++

# ShouldWarnOutOfDateAddOns

Checks whether the game should warn the player about outdated add-ons.

## Signature

```lua
ShouldWarnOutOfDateAddOns()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| warnOutOfDateAddons | bool | None |

## Example

```lua
if GetAddOnManager():ShouldWarnOutOfDateAddOns() then
    table.insert(self.list,
    {
        dataType = NOTIFICATIONS_ALERT_DATA,
        notificationType = NOTIFICATION_TYPE_OUT_OF_DATE_ADDONS,
    })
end
```

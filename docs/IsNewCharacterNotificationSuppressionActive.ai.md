+++
title = "IsNewCharacterNotificationSuppressionActive"
api_version = "101051"
category = "General"
+++

# IsNewCharacterNotificationSuppressionActive

Checks whether the New Character Notification Suppression interval is currently active.

## Signature

```lua
IsNewCharacterNotificationSuppressionActive()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isSuppressionActive | bool | Returns `true` if the New Character Notification Suppression interval is active, otherwise returns `false`. |

## Example

```lua
if IsNewCharacterNotificationSuppressionActive() then
    -- Suppress this alert if the brief New Character Notification Suppression interval is active during their initial login.
    return nil
end

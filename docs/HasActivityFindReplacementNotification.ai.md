+++
title = "HasActivityFindReplacementNotification"
api_version = "101051"
category = "General"
+++

# HasActivityFindReplacementNotification

Checks if an activity find replacement notification is currently pending.

## Signature

```lua
HasActivityFindReplacementNotification()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasfindReplacementNotification | bool | Indicates whether an activity find replacement notification is pending. |

## Example

```lua
if HasActivityFindReplacementNotification() then
    -- Handle the notification
end

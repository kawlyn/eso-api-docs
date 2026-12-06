+++
title = "HasLFGReadyCheckNotification"
api_version = "101051"
category = "General"
+++

# HasLFGReadyCheckNotification

Checks if an LFG ready check notification is currently active.

## Signature

```lua
HasLFGReadyCheckNotification()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasReadyCheckNotification | bool | True if an LFG ready check notification is currently active. |

## Example

```lua
if HasLFGReadyCheckNotification() then
    -- Logic to handle the ready check notification
end

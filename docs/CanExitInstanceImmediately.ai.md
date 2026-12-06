+++
title = "CanExitInstanceImmediately"
api_version = "101051"
category = "Group & Instance"
+++

# CanExitInstanceImmediately

Checks if the player can leave the current instance immediately.

## Signature

```lua
CanExitInstanceImmediately()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canExitInstanceImmediately | bool | True if the player can leave the instance immediately; otherwise, false. |

## Example

```lua
if CanExitInstanceImmediately() then
    -- Add menu entry to leave the instance
end

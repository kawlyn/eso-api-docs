+++
title = "IsStuckFixPending"
api_version = "101051"
category = "General"
+++

# IsStuckFixPending

Checks if a stuck fix is currently pending for the player.

## Signature

```lua
IsStuckFixPending()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isStuckFixPending | bool | True if a stuck fix is pending, otherwise false. |

## Example

```lua
if IsStuckFixPending() then
    print("Stuck fix is pending.")
end

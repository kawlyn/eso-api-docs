+++
title = "IsPlayerActivated"
api_version = "101051"
category = "General"
+++

# IsPlayerActivated

Checks whether the player is currently active and ready to interact.

## Signature

```lua
IsPlayerActivated()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| activated | bool | True if the player is active, false otherwise. |

## Example

```lua
if IsPlayerActivated() then
    print("Player is active")
end

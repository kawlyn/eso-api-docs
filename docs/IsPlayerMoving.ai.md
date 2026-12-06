+++
title = "IsPlayerMoving"
api_version = "101051"
category = "General"
+++

# IsPlayerMoving

Checks whether the player character is currently moving.

## Signature

```lua
IsPlayerMoving()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| moving | bool | True if the player is moving, false otherwise. |

## Example

```lua
if IsPlayerMoving() then
    print("Player is moving")
end

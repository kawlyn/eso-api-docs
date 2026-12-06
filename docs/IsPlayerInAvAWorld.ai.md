+++
title = "IsPlayerInAvAWorld"
api_version = "101051"
category = "General"
+++

# IsPlayerInAvAWorld

Checks if the player is currently in the Alliance War (AvA) world.

## Signature

```lua
IsPlayerInAvAWorld()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isInAvAWorld | bool | true if the player is in the Alliance War world, otherwise false. |

## Example

```lua
if IsPlayerInAvAWorld() then
    print("Player is in the Alliance War world")
end

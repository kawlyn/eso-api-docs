+++
title = "CanLeaveCurrentLocationViaTeleport"
api_version = "101051"
category = "General"
+++

# CanLeaveCurrentLocationViaTeleport

Checks whether the player is allowed to leave their current location to teleport.

## Signature

```lua
CanLeaveCurrentLocationViaTeleport()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canLeaveCurrentLocationViaTeleport | bool | `true` if the player can leave the current location via teleport, `false` otherwise. |

## Example

```lua
if CanLeaveCurrentLocationViaTeleport() then
    -- Proceed with teleportation
end

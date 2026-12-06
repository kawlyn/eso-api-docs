+++
title = "StopAllMovement"
api_version = "101051"
category = "General"
+++

# StopAllMovement

Stops the player's movement.

## Signature

```lua
StopAllMovement()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
function ZO_StopMovementFragment:Show()
    StopAllMovement()
    self:OnShown()
end

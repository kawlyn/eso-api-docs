+++
title = "IsNearDuelBoundary"
api_version = "101051"
category = "General"
+++

# IsNearDuelBoundary

Checks if the player is currently near a duel boundary.

## Signature

```lua
IsNearDuelBoundary()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | No parameters |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isNearBoundary | bool | Returns true if the player is near a duel boundary. |

## Example

```lua
if IsNearDuelBoundary() then
    -- Handle near boundary event
end

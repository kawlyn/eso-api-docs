+++
title = "DoesCurrentMapShowPlayerWorld"
api_version = "101051"
category = "General"
+++

# DoesCurrentMapShowPlayerWorld

Checks if the currently displayed map is the player's home world.

## Signature

```lua
DoesCurrentMapShowPlayerWorld()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | No parameters |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isInMap | bool | True if the current map is the player's world, false otherwise. |

## Example

```lua
if DoesCurrentMapShowPlayerWorld() then
    -- Logic for player world map
end

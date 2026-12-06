+++
title = "IsActiveWorldBattleground"
api_version = "101051"
category = "General"
+++

# IsActiveWorldBattleground

Checks if the player is currently in a world battleground.

## Signature

```lua
IsActiveWorldBattleground()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isInBattleground | bool | True if the player is currently in a world battleground, otherwise false. |

## Example

```lua
if IsActiveWorldBattleground() then
    if GetCurrentBattlegroundState() == BATTLEGROUND_STATE_FINISHED then
        -- Handle end of game logic
    end
end

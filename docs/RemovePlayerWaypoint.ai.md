+++
title = "RemovePlayerWaypoint"
api_version = "101051"
category = "General"
+++

# RemovePlayerWaypoint

Removes the player's waypoint from the world map.

## Signature

```lua
RemovePlayerWaypoint()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | No parameters. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | No return values. |

## Example

```lua
function ZO_WorldMap_RemovePlayerWaypoint()
    RemovePlayerWaypoint()
    WORLD_MAP_MANAGER:DoMouseExitForPinType(MAP_PIN_TYPE_PLAYER_WAYPOINT)
end

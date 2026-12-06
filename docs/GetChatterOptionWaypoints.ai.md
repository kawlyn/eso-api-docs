+++
title = "GetChatterOptionWaypoints"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# GetChatterOptionWaypoints

Returns the waypoint ID for a specific chatter option index.

## Signature

```lua
GetChatterOptionWaypoints(luaindex optionIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| optionIndex | luaindex | The index of the chatter option. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| waypointId | integer | The waypoint ID associated with the option. |

## Example

```lua
local waypointIdTable = { GetChatterOptionWaypoints(i) }

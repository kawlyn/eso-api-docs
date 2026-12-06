+++
title = "GetAdventureZoneEventLocationState"
api_version = "101051"
category = "General"
+++

# GetAdventureZoneEventLocationState

Returns the current state of a specific adventure zone world event location.

## Signature

```lua
GetAdventureZoneEventLocationState(luaindex locationIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| locationIndex | luaindex | Index of the event location. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| locationState | AdventureZoneWorldEventLocationState | The state of the event location. |

## Example

```lua
local eventState = GetAdventureZoneEventLocationState(index)
if eventState == ADVENTURE_ZONE_WORLD_EVENT_LOCATION_STATE_INACTIVE then
    -- Handle inactive state
end

+++
title = "ShowAdventureZoneEventLocationOnMap"
api_version = "101051"
category = "General"
+++

# ShowAdventureZoneEventLocationOnMap

Displays the location of an adventure zone event on the player's map using the provided index.

## Signature

```lua
ShowAdventureZoneEventLocationOnMap(luaindex locationIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| locationIndex | luaindex | The index of the adventure zone event location to display on the map. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ShowAdventureZoneEventLocationOnMap(self.selectedEvent)

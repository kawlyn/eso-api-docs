+++
title = "GetAdventureZoneEventLocationName"
api_version = "101051"
category = "General"
+++

# GetAdventureZoneEventLocationName

Returns the name of the adventure zone event location for a given index.

## Signature

```lua
GetAdventureZoneEventLocationName(*luaindex* _locationIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| locationIndex | luaindex | The index of the adventure zone event location. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| locationName | string | The name of the adventure zone event location. |

## Example

```lua
local index = 1
local locationName = GetAdventureZoneEventLocationName(index)
print(locationName)

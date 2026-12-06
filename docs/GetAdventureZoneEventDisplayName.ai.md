+++
title = "GetAdventureZoneEventDisplayName"
api_version = "101051"
category = "General"
+++

# GetAdventureZoneEventDisplayName

Returns the display name of an adventure zone event for a given location index.

## Signature

```lua
GetAdventureZoneEventDisplayName(*luaindex* _locationIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| locationIndex | luaindex | The index of the adventure zone event location. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the adventure zone event. |

## Example

```lua
local displayName = GetAdventureZoneEventDisplayName(1)

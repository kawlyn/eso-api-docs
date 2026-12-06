+++
title = "GetAdventureZoneEventLocationBackgroundFileIndex"
api_version = "101051"
category = "General"
+++

# GetAdventureZoneEventLocationBackgroundFileIndex

Returns the file index of the background texture for an adventure zone event location.

## Signature

```lua
GetAdventureZoneEventLocationBackgroundFileIndex(luaindex locationIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| locationIndex | luaindex | The index of the adventure zone event location. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| fileIndex | textureName | The file index of the background texture for the event location. |

## Example

```lua
local texture = GetAdventureZoneEventLocationBackgroundFileIndex(1)

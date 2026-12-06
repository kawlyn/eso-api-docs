+++
title = "GetAdventureZoneEventLocationStartTimestampMs"
api_version = "101051"
category = "General"
+++

# GetAdventureZoneEventLocationStartTimestampMs

Retrieves the start timestamp in milliseconds for a specific adventure zone event location.

## Signature

```lua
GetAdventureZoneEventLocationStartTimestampMs(locationIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| locationIndex | luaindex | The index of the adventure zone event location. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| startTimestamp | integer53 | The start timestamp in milliseconds for the event location. |

## Example

```lua
local timestamp = GetAdventureZoneEventLocationStartTimestampMs(1)

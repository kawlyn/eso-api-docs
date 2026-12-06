+++
title = "GetZoneIndex"
api_version = "101051"
category = "General"
+++

# GetZoneIndex

Returns the index of a zone based on its ID.

## Signature

```lua
GetZoneIndex(*integer* _zoneId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The ID of the zone to look up. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneIndex | luaindex | The index of the specified zone. |

## Example

```lua
local zoneId = 1
local zoneIndex = GetZoneIndex(zoneId)

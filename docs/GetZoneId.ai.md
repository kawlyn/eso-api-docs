+++
title = "GetZoneId"
api_version = "101051"
category = "General"
+++

# GetZoneId

Returns the zone ID corresponding to the provided zone index.

## Signature

```lua
GetZoneId(*luaindex* _zoneIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneIndex | luaindex | The index of the zone. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The ID of the zone. |

## Example

```lua
local zoneIndex = GetUnitZoneIndex("player")
local zoneId = GetZoneId(zoneIndex)

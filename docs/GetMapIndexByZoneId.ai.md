+++
title = "GetMapIndexByZoneId"
api_version = "101051"
category = "General"
+++

# GetMapIndexByZoneId

Returns the map index for the specified zone ID, or nil if the zone is not found.

## Signature

```lua
GetMapIndexByZoneId(*integer* _zoneId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The zone ID to look up. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex:nilable | The map index for the zone, or nil if the zone is not found. |

## Example

```lua
local zoneId = 1
local mapIndex = GetMapIndexByZoneId(zoneId)
if mapIndex then
    SetMapToMapListIndex(mapIndex)
end

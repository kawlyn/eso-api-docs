+++
title = "GetZoneIndexByMapId"
api_version = "101051"
category = "General"
+++

# GetZoneIndexByMapId

Returns the zone index associated with a specific map ID.

## Signature

```lua
GetZoneIndexByMapId(*integer* _mapId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| mapId | integer | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneIndex | luaindex:nilable | None |

## Example

```lua
local zoneIndex = GetZoneIndexByMapId(12345)

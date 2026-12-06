+++
title = "GetMapInfoByIndex"
api_version = "101051"
category = "General"
+++

# GetMapInfoByIndex

Retrieves information about a map at the specified index.

## Signature

```lua
GetMapInfoByIndex(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the map to retrieve information for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the map. |
| mapType | [UIMapType|#UIMapType] | The type of the map. |
| mapContentType | [MapContentType|#MapContentType] | The content type of the map. |
| zoneIndex | luaindex | The index of the zone. |
| description | string | The description of the map. |

## Example

```lua
local name, mapType, mapContentType, zoneIndex, description = GetMapInfoByIndex(1)

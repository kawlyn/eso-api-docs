+++
title = "GetMapInfoById"
api_version = "101051"
category = "General"
+++

# GetMapInfoById

Returns information about a map based on its unique identifier.

## Signature

```lua
GetMapInfoById(*integer* _mapId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| mapId | integer | The unique identifier of the map. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The localized name of the map. |
| mapType | UIMapType | The type of the map. |
| mapContentType | MapContentType | The content type of the map. |
| zoneIndex | luaindex | The index of the map's zone. |
| description | string | The localized description of the map. |

## Example

No examples found in call sites.

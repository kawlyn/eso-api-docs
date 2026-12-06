+++
title = "GetZoneNameByIndex"
api_version = "101051"
category = "General"
+++

# GetZoneNameByIndex

Returns the localized name of the zone at the specified index.

## Signature

```lua
GetZoneNameByIndex(*luaindex* _zoneIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneIndex | luaindex | The index of the zone. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneName | string | The localized name of the zone. |

## Example

```lua
local zoneName = GetZoneNameByIndex(1)

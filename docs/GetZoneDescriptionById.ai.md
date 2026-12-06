+++
title = "GetZoneDescriptionById"
api_version = "101051"
category = "General"
+++

# GetZoneDescriptionById

Returns the description string for a specific zone ID.

## Signature

```lua
GetZoneDescriptionById(*integer* _zoneId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The ID of the zone. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The description of the zone. |

## Example

```lua
local zoneId = 1
local description = GetZoneDescriptionById(zoneId)

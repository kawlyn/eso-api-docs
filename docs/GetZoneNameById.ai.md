+++
title = "GetZoneNameById"
api_version = "101051"
category = "General"
+++

# GetZoneNameById

Returns the localized name of the zone corresponding to the provided zone ID.

## Signature

```lua
GetZoneNameById(zoneId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The ID of the zone. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The localized name of the zone. |

## Example

```lua
local zoneName = GetZoneNameById(TRIBUTE_CHAPTER_ZONE_ID)

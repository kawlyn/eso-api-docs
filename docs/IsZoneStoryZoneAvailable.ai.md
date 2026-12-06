+++
title = "IsZoneStoryZoneAvailable"
api_version = "101051"
category = "General"
+++

# IsZoneStoryZoneAvailable

Checks if a story zone is available for the specified zone ID.

## Signature

```lua
IsZoneStoryZoneAvailable(*integer* _zoneId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The zone ID to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isZoneAvailable | bool | True if the zone is available, false otherwise. |
| errorString | string | An error string if the zone is not available, otherwise nil. |

## Example

```lua
local isZoneAvailable, errorString = IsZoneStoryZoneAvailable(zoneId)

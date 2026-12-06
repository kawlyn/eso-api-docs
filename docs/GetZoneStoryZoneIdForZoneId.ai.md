+++
title = "GetZoneStoryZoneIdForZoneId"
api_version = "101051"
category = "General"
+++

# GetZoneStoryZoneIdForZoneId

Returns the story zone ID associated with the provided zone ID.

## Signature

```lua
GetZoneStoryZoneIdForZoneId(*integer* _zoneId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The zone ID to look up. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneStoryZoneId | integer | The story zone ID associated with the provided zone ID. |

## Example

```lua
local zoneId = 1
local zoneStoryZoneId = GetZoneStoryZoneIdForZoneId(zoneId)
return zoneStoryZoneId

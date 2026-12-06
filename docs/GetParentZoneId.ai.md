+++
title = "GetParentZoneId"
api_version = "101051"
category = "General"
+++

# GetParentZoneId

Returns the ID of the parent zone for a given zone ID.

## Signature

```lua
GetParentZoneId(*integer* _zoneId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The zone ID to find the parent of. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| parentZoneId | integer | The ID of the parent zone. |

## Example

```lua
local zoneId = GetZoneId(zoneIndex)
local parentZoneId = GetParentZoneId(zoneId)

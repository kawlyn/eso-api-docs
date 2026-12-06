+++
title = "GetHouseZoneId"
api_version = "101051"
category = "General"
+++

# GetHouseZoneId

Returns the zone ID associated with a specific house ID.

## Signature

```lua
GetHouseZoneId(*integer* _houseId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| houseId | integer | The ID of the house to look up. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The zone ID of the house. Returns 0 if the house ID is invalid. |

## Example

```lua
local zoneId = GetHouseZoneId(12345)
if zoneId == 0 then
    -- Invalid house ID
end

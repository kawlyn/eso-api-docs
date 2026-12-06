+++
title = "GetHouseFoundInZoneId"
api_version = "101051"
category = "General"
+++

# GetHouseFoundInZoneId

Returns the zone ID associated with the specified house ID.

## Signature

```lua
GetHouseFoundInZoneId(integer houseId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| houseId | integer | The ID of the house to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The ID of the zone where the house is located. |

## Example

```lua
local houseZoneId = GetHouseFoundInZoneId(houseId)

+++
title = "GetCurrentZoneHouseId"
api_version = "101051"
category = "General"
+++

# GetCurrentZoneHouseId

Returns the ID of the house located in the current zone.

## Signature

```lua
GetCurrentZoneHouseId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| houseId | integer | The ID of the house in the current zone, or 0 if the player is not in a house. |

## Example

```lua
local currentHouse = GetCurrentZoneHouseId()

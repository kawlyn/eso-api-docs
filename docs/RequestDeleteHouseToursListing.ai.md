+++
title = "RequestDeleteHouseToursListing"
api_version = "101051"
category = "General"
+++

# RequestDeleteHouseToursListing

Requests the deletion of a player's house tours listing for the specified house.

## Signature

```lua
RequestDeleteHouseToursListing(*integer* _houseId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| houseId | integer | The ID of the house whose listing is to be deleted. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local houseId = 12345
RequestDeleteHouseToursListing(houseId)

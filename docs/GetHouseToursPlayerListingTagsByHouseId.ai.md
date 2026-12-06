+++
title = "GetHouseToursPlayerListingTagsByHouseId"
api_version = "101051"
category = "General"
+++

# GetHouseToursPlayerListingTagsByHouseId

Returns tags for the player's house tour listing for the specified house ID.

## Signature

```lua
GetHouseToursPlayerListingTagsByHouseId(*integer* _houseId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| houseId | integer | The ID of the house. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tag | table | A table of tags associated with the house tour listing. |

## Example

```lua
local tags = GetHouseToursPlayerListingTagsByHouseId(houseId)

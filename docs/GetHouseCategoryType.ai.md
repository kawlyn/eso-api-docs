+++
title = "GetHouseCategoryType"
api_version = "101051"
category = "General"
+++

# GetHouseCategoryType

Returns the category type of the specified house.

## Signature

```lua
GetHouseCategoryType(houseId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| houseId | integer | The ID of the house. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| houseType | HouseCategoryType | The category type of the specified house. |

## Example

```lua
local houseCategory = GetHouseCategoryType(houseId)
local houseCategoryName = GetString("SI_HOUSECATEGORYTYPE", houseCategory)

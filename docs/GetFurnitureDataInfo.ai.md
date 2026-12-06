+++
title = "GetFurnitureDataInfo"
api_version = "101051"
category = "General"
+++

# GetFurnitureDataInfo

Returns category, subcategory, theme, and placement limit type for a specific piece of furniture.

## Signature

```lua
GetFurnitureDataInfo(*integer* _furnitureDataId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureDataId | integer | The unique identifier for the furniture data. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryId | integer:nilable | The category ID of the furniture. |
| subcategoryId | integer:nilable | The subcategory ID of the furniture. |
| furnitureTheme | [FurnitureThemeType|#FurnitureThemeType] | The theme type of the furniture. |
| placementLimitType | [HousingFurnishingLimitType|#HousingFurnishingLimitType] | The limit type for placing the furniture. |

## Example

```lua
local categoryId, subcategoryId, furnitureTheme, limitType = GetFurnitureDataInfo(furnitureDataId)

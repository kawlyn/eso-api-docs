+++
title = "HousingEditorCreateFurnitureForPlacementFromMarketProduct"
api_version = "101051"
category = "General"
+++

# HousingEditorCreateFurnitureForPlacementFromMarketProduct

Creates furniture for placement in the housing editor based on a specified market product ID.

## Signature

```lua
function HousingEditorCreateFurnitureForPlacementFromMarketProduct(marketProductId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The ID of the market product to create furniture from. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| success | bool | True if the furniture was successfully created, otherwise false. |

## Example

```lua
HousingEditorCreateFurnitureForPlacementFromMarketProduct(marketProductData:GetId())

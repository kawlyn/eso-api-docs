+++
title = "GetPlacedHousingFurnitureInfo"
api_version = "101051"
category = "General"
+++

# GetPlacedHousingFurnitureInfo

Retrieves information about a specific piece of furniture placed in a player's house.

## Signature

```lua
GetPlacedHousingFurnitureInfo(*id64* _furnitureId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureId | id64 | The ID of the placed furniture to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemName | string | The localized name of the furniture. |
| icon | textureName | The texture name for the furniture icon. |
| furnitureDataId | integer | The internal data ID of the furniture. |

## Example

```lua
local itemName, icon, furnitureDataId = GetPlacedHousingFurnitureInfo(123456789)
print(itemName)

+++
title = "GetPlacedHousingFurnitureDisplayQuality"
api_version = "101051"
category = "General"
+++

# GetPlacedHousingFurnitureDisplayQuality

Returns the display quality of a placed piece of furniture in the player's housing.

## Signature

```lua
GetPlacedHousingFurnitureDisplayQuality(*id64* _furnitureId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureId | id64 | The ID of the placed furniture item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayQuality | [ItemDisplayQuality|#ItemDisplayQuality] | The display quality of the furniture item. |

## Example

```lua
local displayQuality = GetPlacedHousingFurnitureDisplayQuality(retrievableFurnitureId)

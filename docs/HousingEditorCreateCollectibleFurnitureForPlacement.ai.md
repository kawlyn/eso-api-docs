+++
title = "HousingEditorCreateCollectibleFurnitureForPlacement"
api_version = "101051"
category = "Collectibles"
+++

# HousingEditorCreateCollectibleFurnitureForPlacement

Attempts to create a furniture item for placement in the housing editor based on the provided collectible ID.

## Signature

```lua
HousingEditorCreateCollectibleFurnitureForPlacement(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| success | bool | True if the furniture was created successfully, false otherwise. |

## Example

```lua
local success = HousingEditorCreateCollectibleFurnitureForPlacement(collectibleId)

+++
title = "HousingEditorCanPlaceCollectible"
api_version = "101051"
category = "Collectibles"
+++

# HousingEditorCanPlaceCollectible

Checks whether a specific collectible can be placed in the current house or housing editor context.

## Signature

```lua
HousingEditorCanPlaceCollectible(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| success | bool | True if the collectible can be placed, false otherwise. |

## Example

```lua
if HousingEditorCanPlaceCollectible(collectibleId) then
    -- Logic to place the collectible
end

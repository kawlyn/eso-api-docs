+++
title = "GetNumOutfitStyleItemMaterials"
api_version = "101051"
category = "General"
+++

# GetNumOutfitStyleItemMaterials

Returns the number of item materials associated with the specified outfit style ID.

## Signature

```lua
GetNumOutfitStyleItemMaterials(*integer* _outfitStyleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| outfitStyleId | integer | The ID of the outfit style. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numItemMaterials | integer | The number of item materials for the outfit style. |

## Example

```lua
local numMaterials = GetNumOutfitStyleItemMaterials(outfitStyleId)

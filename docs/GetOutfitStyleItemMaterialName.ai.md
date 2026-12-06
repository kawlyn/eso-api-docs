+++
title = "GetOutfitStyleItemMaterialName"
api_version = "101051"
category = "General"
+++

# GetOutfitStyleItemMaterialName

Retrieves the name of a specific material for an outfit style item based on the provided style ID and material index.

## Signature

```lua
GetOutfitStyleItemMaterialName(integer outfitStyleId, luaindex itemMaterialIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| outfitStyleId | integer | The ID of the outfit style. |
| itemMaterialIndex | luaindex | The index of the material. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| materialName | string | The name of the material. |

## Example

```lua
local numMaterials = GetNumOutfitStyleItemMaterials(outfitStyleId)
for i = 1, numMaterials do
    local materialName = GetOutfitStyleItemMaterialName(outfitStyleId, i)
end

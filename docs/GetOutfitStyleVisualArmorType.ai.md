+++
title = "GetOutfitStyleVisualArmorType"
api_version = "101051"
category = "General"
+++

# GetOutfitStyleVisualArmorType

Returns the visual armor type for a given outfit style ID.

## Signature

```lua
GetOutfitStyleVisualArmorType(integer outfitStyleId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| outfitStyleId | integer | The ID of the outfit style to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| visualArmorType | VisualArmorType | The visual armor type of the outfit style. |

## Example

```lua
local visualType = GetOutfitStyleVisualArmorType(styleId)

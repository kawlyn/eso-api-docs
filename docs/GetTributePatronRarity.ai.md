+++
title = "GetTributePatronRarity"
api_version = "101051"
category = "General"
+++

# GetTributePatronRarity

Returns the rarity of a specific Tribute patron.

## Signature

```lua
GetTributePatronRarity(integer patronId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the patron. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemRarity | ItemDisplayQuality | The rarity of the patron. |

## Example

```lua
local rarity = GetTributePatronRarity(patronId)
local color = GetItemQualityColor(rarity)

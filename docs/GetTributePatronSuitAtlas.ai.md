+++
title = "GetTributePatronSuitAtlas"
api_version = "101051"
category = "General"
+++

# GetTributePatronSuitAtlas

Returns the atlas names for a patron's suit and its glow effect based on the provided patron ID and card type.

## Signature

```lua
GetTributePatronSuitAtlas(*integer* _patronId_, *[TributeCardType|#TributeCardType]* _cardType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the patron. |
| cardType | [TributeCardType|#TributeCardType] | The type of card. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| suitAtlas | textureName | The atlas name for the suit. |
| suitAtlasGlow | textureName | The atlas name for the suit glow. |

## Example

```lua
local atlas, glow = GetTributePatronSuitAtlas(patronId, cardType)

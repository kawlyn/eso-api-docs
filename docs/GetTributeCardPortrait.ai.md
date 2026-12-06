+++
title = "GetTributeCardPortrait"
api_version = "101051"
category = "General"
+++

# GetTributeCardPortrait

Retrieves the texture file names for a tribute card's portrait and its glow effect.

## Signature

```lua
GetTributeCardPortrait(*integer* _cardDefId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| cardDefId | integer | The ID of the tribute card definition. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| portrait | textureName | The texture file name for the card's portrait. |
| portraitGlow | textureName | The texture file name for the card's portrait glow. |

## Example

```lua
local portraitImage, portraitGlowImage = GetTributeCardPortrait(cardDefId)
cardControl.portrait:SetTexture(portraitImage)

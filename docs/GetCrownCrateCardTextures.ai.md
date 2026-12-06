+++
title = "GetCrownCrateCardTextures"
api_version = "101051"
category = "General"
+++

# GetCrownCrateCardTextures

Returns the texture names for the back and face of a Crown Crate card, including glow versions.

## Signature

```lua
GetCrownCrateCardTextures(*integer* _crateId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| crateId | integer | The ID of the Crown Crate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| cardBackImage | textureName | The texture name for the card back. |
| cardBackGlowImage | textureName | The texture name for the card back glow. |
| cardFaceImage | textureName | The texture name for the card face. |
| cardFaceGlowImage | textureName | The texture name for the card face glow. |

## Example

```lua
local backImage, backGlowImage, faceImage, faceGlowImage = GetCrownCrateCardTextures(GetCurrentCrownCrateId())

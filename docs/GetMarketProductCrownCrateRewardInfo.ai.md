+++
title = "GetMarketProductCrownCrateRewardInfo"
api_version = "101051"
category = "General"
+++

# GetMarketProductCrownCrateRewardInfo

Returns information about the reward associated with a specific crown crate market product.

## Signature

```lua
GetMarketProductCrownCrateRewardInfo(*integer* _marketProductId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The ID of the market product. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardName | string | The name of the reward. |
| rewardTypeText | string | Text describing the reward type. |
| cardFaceImage | textureName | The texture file for the card face image. |
| cardFaceFrameAccentImage | textureName | The texture file for the card frame accent image. |
| stackCount | integer | The number of items in the stack. |

## Example

```lua
local rewardName, rewardTypeText, cardFaceImage, cardFaceFrameAccentImage = GetMarketProductCrownCrateRewardInfo(marketProductId)

+++
title = "GetMarketProductAssociatedAchievementId"
api_version = "101051"
category = "General"
+++

# GetMarketProductAssociatedAchievementId

Returns the achievement ID associated with a specific market product.

## Signature

```lua
GetMarketProductAssociatedAchievementId(marketProductId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The ID of the market product. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| productType | [MarketProductType|#MarketProductType] | The associated achievement ID. |

## Example

```lua
local associatedAchievementId = GetMarketProductAssociatedAchievementId(marketProductId)
if associatedAchievementId > 0 then
    -- Logic to handle the achievement
end

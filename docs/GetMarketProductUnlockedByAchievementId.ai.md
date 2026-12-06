+++
title = "GetMarketProductUnlockedByAchievementId"
api_version = "101051"
category = "General"
+++

# GetMarketProductUnlockedByAchievementId

Returns the achievement ID required to unlock the specified market product, or 0 if no achievement is required.

## Signature

```lua
GetMarketProductUnlockedByAchievementId(*integer* _marketProductId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The ID of the market product to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The achievement ID required to unlock the product, or 0 if no achievement is required. |

## Example

```lua
local marketProductId = 12345
local achievementId = GetMarketProductUnlockedByAchievementId(marketProductId)
if achievementId ~= 0 then
    print("Achievement required: " .. achievementId)
end

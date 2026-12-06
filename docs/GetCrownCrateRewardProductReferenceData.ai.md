+++
title = "GetCrownCrateRewardProductReferenceData"
api_version = "101051"
category = "General"
+++

# GetCrownCrateRewardProductReferenceData

Returns the product type and reference data ID for a specific Crown Crate reward index.

## Signature

```lua
GetCrownCrateRewardProductReferenceData(*luaindex* _rewardIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardIndex | luaindex | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardProductType | [MarketProductType|#MarketProductType] | None |
| referenceDataId | integer | None |

## Example

```lua
local rewardProductType, rewardReferenceDataId = GetCrownCrateRewardProductReferenceData(rewardIndex)

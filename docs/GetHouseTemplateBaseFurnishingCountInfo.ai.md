+++
title = "GetHouseTemplateBaseFurnishingCountInfo"
api_version = "101051"
category = "General"
+++

# GetHouseTemplateBaseFurnishingCountInfo

Retrieves the number of base furnishings and the furnishing limit for a specific type within a house template.

## Signature

```lua
GetHouseTemplateBaseFurnishingCountInfo(*integer* _houseTemplateId_, *[HousingFurnishingLimitType|#HousingFurnishingLimitType]* _furnishingType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| houseTemplateId | integer | The ID of the house template. |
| furnishingType | HousingFurnishingLimitType | The type of furnishing limit to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| initialFurnishingCount | integer | The number of base furnishings for the specified type. |
| furnishingLimit | integer | The furnishing limit for the specified type. |

## Example

```lua
for furnishingLimitType = HOUSING_FURNISHING_LIMIT_TYPE_ITERATION_BEGIN, HOUSING_FURNISHING_LIMIT_TYPE_ITERATION_END do
    local initialFurnishingCount, furnishingLimit = GetHouseTemplateBaseFurnishingCountInfo(houseTemplateId, furnishingLimitType)
end

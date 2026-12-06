+++
title = "GetNumHouseFurnishingsPlaced"
api_version = "101051"
category = "General"
+++

# GetNumHouseFurnishingsPlaced

Returns the number of furnishings placed for a specific limit type.

## Signature

```lua
GetNumHouseFurnishingsPlaced(limitType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| limitType | [HousingFurnishingLimitType|#HousingFurnishingLimitType] | The limit type to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numFurnishingsPlaced | integer | The count of placed furnishings. |

## Example

```lua
local limitType = HOUSING_FURNISHING_LIMIT_TYPE_GENERAL
local count = GetNumHouseFurnishingsPlaced(limitType)

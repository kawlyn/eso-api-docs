+++
title = "GetItemLinkFurnishingLimitType"
api_version = "101051"
category = "General"
+++

# GetItemLinkFurnishingLimitType

Returns the furnishing limit type associated with a specific item link.

## Signature

```lua
GetItemLinkFurnishingLimitType(*string* _itemLink_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| furnishingLimitType | [HousingFurnishingLimitType|#HousingFurnishingLimitType] | The furnishing limit type of the item. |

## Example

```lua
local itemLink = "someItemLinkString"
local furnishingLimitType = GetItemLinkFurnishingLimitType(itemLink)
local furnishingLimitName = GetString("SI_HOUSINGFURNISHINGLIMITTYPE", furnishingLimitType)

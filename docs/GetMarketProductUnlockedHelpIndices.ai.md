+++
title = "GetMarketProductUnlockedHelpIndices"
api_version = "101051"
category = "General"
+++

# GetMarketProductUnlockedHelpIndices

Gets help indices for a market product that has been unlocked.

## Signature

```lua
GetMarketProductUnlockedHelpIndices(marketProductId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The ID of the market product. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| endTimeString | string | The help category index and help index for the unlocked market product. |

## Example

```lua
local helpCategoryIndex, helpIndex = GetMarketProductUnlockedHelpIndices(firstMarketProductId)

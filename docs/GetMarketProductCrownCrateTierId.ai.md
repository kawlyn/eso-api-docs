+++
title = "GetMarketProductCrownCrateTierId"
api_version = "101051"
category = "General"
+++

# GetMarketProductCrownCrateTierId

Returns the tier ID of the crown crate associated with a specific market product ID.

## Signature

```lua
GetMarketProductCrownCrateTierId(*integer* _marketProductId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The ID of the market product. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| crownCrateTierId | integer | The tier ID of the crown crate associated with the market product. |

## Example

```lua
local tierId = GetMarketProductCrownCrateTierId(marketProductId)

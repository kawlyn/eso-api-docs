+++
title = "IsPreviewingMarketProduct"
api_version = "101051"
category = "General"
+++

# IsPreviewingMarketProduct

Checks whether a specific market product is currently being previewed.

## Signature

```lua
IsPreviewingMarketProduct(*integer* _marketProductId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The ID of the market product. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isBeingPreviewed | bool | True if the product is being previewed, otherwise false. |

## Example

```lua
local productId = 12345
if IsPreviewingMarketProduct(productId) then
    print("Product is currently being previewed.")
end

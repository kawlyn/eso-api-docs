+++
title = "GetTamrielTomeSkuId"
api_version = "101051"
category = "General"
+++

# GetTamrielTomeSkuId

Retrieves the SKU ID for a specific Tamriel tome definition and product type.

## Signature

```lua
GetTamrielTomeSkuId(integer tamrielTomeDefId, [TamrielTomeProductType|#TamrielTomeProductType] tamrielTomeProductType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tamrielTomeDefId | integer | The definition ID of the Tamriel tome. |
| tamrielTomeProductType | [TamrielTomeProductType|#TamrielTomeProductType] | The product type of the Tamriel tome. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| skuDefId | integer | The SKU ID for the specified tome and product type. |

## Example

```lua
local tomeId = 12345
local productType = TAMRIEL_TOME_PRODUCT_TYPE_PREMIUM_PLUS
local skuId = GetTamrielTomeSkuId(tomeId, productType)
if skuId then
    print("SKU ID: " .. skuId)
end

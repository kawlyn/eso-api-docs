+++
title = "HasTamrielTomeProductType"
api_version = "101051"
category = "General"
+++

# HasTamrielTomeProductType

Checks if the player owns a specific tome ID with a given product type.

## Signature

```lua
HasTamrielTomeProductType(*integer* _tomeId_, *[TamrielTomeProductType|#TamrielTomeProductType]* _productType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tomeId | integer | The ID of the tome to check. |
| productType | [TamrielTomeProductType|#TamrielTomeProductType] | The specific product type to check for ownership. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasLevel | bool | True if the player owns the specified tome and product type combination; otherwise, false. |

## Example

```lua
local hasPremiumTome = false
for productTypeId = TAMRIEL_TOME_PRODUCT_TYPE_ITERATION_BEGIN, TAMRIEL_TOME_PRODUCT_TYPE_ITERATION_END do
    if HasTamrielTomeProductType(tomeId, productTypeId) then
        hasPremiumTome = true
        break
    end
end

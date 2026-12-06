+++
title = "DoesMarketProductMatchFilter"
api_version = "101051"
category = "General"
+++

# DoesMarketProductMatchFilter

Checks if a specific market product matches a given set of filter types.

## Signature

```lua
DoesMarketProductMatchFilter(*integer* _marketProductId_, *luaindex:nilable* _presentationIndex_, *integer* _filterTypes_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The ID of the market product to check. |
| presentationIndex | luaindex:nilable | The presentation index of the product. |
| filterTypes | integer | The filter types to check against. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| matchesFilter | bool | True if the product matches the filter types, false otherwise. |

## Example

```lua
local function CheckProduct(id, presentationIndex, filterType)
    if DoesMarketProductMatchFilter(id, presentationIndex, filterType) then
        return true
    end
    return false
end

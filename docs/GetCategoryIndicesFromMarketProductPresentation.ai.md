+++
title = "GetCategoryIndicesFromMarketProductPresentation"
api_version = "101051"
category = "General"
+++

# GetCategoryIndicesFromMarketProductPresentation

Retrieves category indices and purchase requirement status for a specific market product presentation.

## Signature

```lua
GetCategoryIndicesFromMarketProductPresentation(*integer* _marketProductId_, *luaindex:nilable* _presentationIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The ID of the market product. |
| presentationIndex | luaindex:nilable | The presentation index of the market product. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| passesPurchaseReq | bool | True if the purchase requirements are met. |
| errorStringId | integer | The ID of the error string if the purchase requirements are not met. |

## Example

```lua
local passesPurchaseReq, errorStringId = GetCategoryIndicesFromMarketProductPresentation(marketProductId, presentationIndex)

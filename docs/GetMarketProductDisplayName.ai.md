+++
title = "GetMarketProductDisplayName"
api_version = "101051"
category = "General"
+++

# GetMarketProductDisplayName

Retrieves the display name of a market product.

## Signature

```lua
GetMarketProductDisplayName(*integer* _marketProductId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The ID of the market product. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| noticeText | string | The display name of the market product. |
| helpCategoryIndex | luaindex:nilable | None |
| helpIndex | luaindex:nilable | None |

## Example

```lua
local displayName = GetMarketProductDisplayName(productId)

+++
title = "GetMarketAnnouncementHelpLinkIndices"
api_version = "101051"
category = "General"
+++

# GetMarketAnnouncementHelpLinkIndices

Returns the help link indices for a specific market announcement product.

## Signature

```lua
GetMarketAnnouncementHelpLinkIndices(*integer* _marketProductId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The ID of the market product. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| helpCategoryIndex | luaindex:nilable | The index for the help category. |
| helpIndex | luaindex:nilable | The index for the specific help item. |

## Example

```lua
local helpCategoryIndex, helpIndex = GetMarketAnnouncementHelpLinkIndices(marketProductId)

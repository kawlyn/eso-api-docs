+++
title = "GetChatCategoryColor"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# GetChatCategoryColor

Retrieves the red, green, and blue color values for a specified chat channel category.

## Signature

```lua
GetChatCategoryColor(*[ChatChannelCategories|#ChatChannelCategories]* _category_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| category | [ChatChannelCategories|#ChatChannelCategories] | The chat channel category to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| red | number | The red component of the color. |
| green | number | The green component of the color. |
| blue | number | The blue component of the color. |

## Example

```lua
local r, g, b = GetChatCategoryColor(CATEGORY_SYSTEM)

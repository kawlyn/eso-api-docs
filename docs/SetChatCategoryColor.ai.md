+++
title = "SetChatCategoryColor"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# SetChatCategoryColor

Sets the color for a specific chat channel category.

## Signature

```lua
SetChatCategoryColor(*[ChatChannelCategories|#ChatChannelCategories]* _category_, *number* _red_, *number* _green_, *number* _blue_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| category | [ChatChannelCategories|#ChatChannelCategories] | The chat channel category to color. |
| red | number | The red color component (0.0 to 1.0). |
| green | number | The green color component (0.0 to 1.0). |
| blue | number | The blue color component (0.0 to 1.0). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetChatCategoryColor(CHAT_CHANNEL_CATEGORY_GUILD, 1.0, 0.0, 0.0)

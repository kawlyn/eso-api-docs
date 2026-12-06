+++
title = "SetChatBubbleCategoryEnabled"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# SetChatBubbleCategoryEnabled

Enables or disables chat bubbles for a specific channel category.

## Signature

```lua
SetChatBubbleCategoryEnabled(*[ChatChannelCategories|#ChatChannelCategories]* _category_, *bool* _enabled_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| category | [ChatChannelCategories|#ChatChannelCategories] | The chat channel category to toggle. |
| enabled | bool | Whether to enable or disable the category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetChatBubbleCategoryEnabled(CHAT_CATEGORY_GUILD, true)

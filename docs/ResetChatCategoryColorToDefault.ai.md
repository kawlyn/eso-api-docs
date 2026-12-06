+++
title = "ResetChatCategoryColorToDefault"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# ResetChatCategoryColorToDefault

Resets the color of a specified chat category to its default value.

## Signature

```lua
ResetChatCategoryColorToDefault(category)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| category | ChatChannelCategories | The chat category to reset. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local category = CHAT_CHANNEL_CATEGORY_GUILD
ResetChatCategoryColorToDefault(category)

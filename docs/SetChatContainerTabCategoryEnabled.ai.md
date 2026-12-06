+++
title = "SetChatContainerTabCategoryEnabled"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# SetChatContainerTabCategoryEnabled

Enables or disables a specific chat channel category for a specific tab within a chat container.

## Signature

```lua
SetChatContainerTabCategoryEnabled(luaindex chatContainerIndex, luaindex tabIndex, [ChatChannelCategories|#ChatChannelCategories] chatCategory, bool enabled)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| chatContainerIndex | luaindex | The index of the chat container. |
| tabIndex | luaindex | The index of the tab within the container. |
| chatCategory | [ChatChannelCategories|#ChatChannelCategories] | The category of the chat channel. |
| enabled | bool | Whether to enable or disable the category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetChatContainerTabCategoryEnabled(1, 1, CHAT_CATEGORY_SYSTEM, true)

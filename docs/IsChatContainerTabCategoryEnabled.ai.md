+++
title = "IsChatContainerTabCategoryEnabled"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# IsChatContainerTabCategoryEnabled

Checks whether a specific chat category is enabled for a specific tab within a chat container.

## Signature

```lua
IsChatContainerTabCategoryEnabled(luaindex chatContainerIndex, luaindex tabIndex, [ChatChannelCategories|#ChatChannelCategories] chatCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| chatContainerIndex | luaindex | The index of the chat container. |
| tabIndex | luaindex | The index of the tab within the container. |
| chatCategory | [ChatChannelCategories|#ChatChannelCategories] | The chat category to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| enabled | bool | True if the category is enabled for the tab, false otherwise. |

## Example

```lua
if IsChatContainerTabCategoryEnabled(1, 1, CHAT_CATEGORY_SYSTEM) then
    print("Category is enabled")
end

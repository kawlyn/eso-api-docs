+++
title = "TransferChatContainerTab"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# TransferChatContainerTab

Moves a chat tab from one index to another within a chat container.

## Signature

```lua
TransferChatContainerTab(*luaindex* _fromChatContainerIndex_, *luaindex* _fromTabIndex_, *luaindex* _toChatContainerIndex_, *luaindex* _toTabIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| fromChatContainerIndex | luaindex | The index of the chat container where the tab is currently located. |
| fromTabIndex | luaindex | The index of the tab to move. |
| toChatContainerIndex | luaindex | The index of the chat container where the tab should be moved. |
| toTabIndex | luaindex | The target index for the tab in the destination container. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
TransferChatContainerTab(self.id, tabIndex, self.id, idealPosition)

+++
title = "ExecuteChatCommand"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# ExecuteChatCommand

Sends a chat command string to the game client.

## Signature

```lua
ExecuteChatCommand(*string* _text_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| text | string | The command string to execute. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ExecuteChatCommand("/who")

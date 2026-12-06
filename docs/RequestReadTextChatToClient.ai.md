+++
title = "RequestReadTextChatToClient"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# RequestReadTextChatToClient

Requests the client to read the provided text chat message aloud.

## Signature

```lua
RequestReadTextChatToClient(*string* _text_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| text | string | The text chat message to be read aloud. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local chatMessage = "This is a test message."
RequestReadTextChatToClient(chatMessage)

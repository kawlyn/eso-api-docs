+++
title = "AcceptAgentChat"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# AcceptAgentChat

Accepts an incoming agent chat request.

## Signature

```lua
AcceptAgentChat()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local isChatRequested = GetAgentChatRequestInfo()
if isChatRequested then
    AcceptAgentChat()
end

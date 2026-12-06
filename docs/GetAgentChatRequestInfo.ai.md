+++
title = "GetAgentChatRequestInfo"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# GetAgentChatRequestInfo

Returns whether an agent chat request is pending and the time elapsed since the request.

## Signature

```lua
GetAgentChatRequestInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isChatRequested | bool | Indicates if an agent chat request is currently pending. |
| millisecondsSinceRequest | integer | The time elapsed since the request was made. |

## Example

```lua
local isRequested, millisecondsSinceRequest = GetAgentChatRequestInfo()
if isRequested then
    AcceptAgentChat()
end

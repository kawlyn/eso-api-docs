+++
title = "DeclineAgentChat"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# DeclineAgentChat

Handles the logic for declining an incoming agent chat request.

## Signature

```lua
DeclineAgentChat()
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
function ZO_AgentChatRequestProvider:Decline(data, button, openedFromKeybind)
    DeclineAgentChat()
end

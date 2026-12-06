+++
title = "SetChatLogEnabled"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# SetChatLogEnabled

Enables or disables the chat log.

## Signature

```lua
SetChatLogEnabled(bool isEnabled)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| isEnabled | bool | Sets the chat log state to enabled or disabled. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetChatLogEnabled(not IsChatLogEnabled())

+++
title = "IsChatLogEnabled"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# IsChatLogEnabled

Checks whether the chat log is currently enabled.

## Signature

```lua
IsChatLogEnabled()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isEnabled | bool | Returns `true` if the chat log is enabled, otherwise `false`. |

## Example

```lua
SetChatLogEnabled(not IsChatLogEnabled())

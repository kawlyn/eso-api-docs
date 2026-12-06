+++
title = "GetChatContainerColors"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# GetChatContainerColors

Retrieves the background color components and alpha range for a specified chat container.

## Signature

```lua
GetChatContainerColors(*luaindex* _chatContainerIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| chatContainerIndex | luaindex | The index of the chat container. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| bgRed | number | The red component of the background color. |
| bgGreen | number | The green component of the background color. |
| bgBlue | number | The blue component of the background color. |
| bgMinAlpha | number | The minimum alpha value for the background color. |
| bgMaxAlpha | number | The maximum alpha value for the background color. |

## Example

```lua
local r, g, b, minAlpha, maxAlpha = GetChatContainerColors(1)

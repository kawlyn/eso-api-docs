+++
title = "SetChatContainerColors"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# SetChatContainerColors

Sets the background color and transparency range for a specific chat container.

## Signature

```lua
SetChatContainerColors(luaindex chatContainerIndex, number bgRed, number bgGreen, number bgBlue, number bgMinAlpha, number bgMaxAlpha)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| chatContainerIndex | luaindex | The index of the chat container to update. |
| bgRed | number | The red component of the background color. |
| bgGreen | number | The green component of the background color. |
| bgBlue | number | The blue component of the background color. |
| bgMinAlpha | number | The minimum alpha value for transparency. |
| bgMaxAlpha | number | The maximum alpha value for transparency. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetChatContainerColors(1, 0, 0, 0, 0, 255)

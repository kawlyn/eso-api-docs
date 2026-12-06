+++
title = "AddMessage"
api_version = "101051"
category = "General"
+++

# AddMessage

Adds a message to a chat log or system with specified color parameters.

## Signature

```lua
AddMessage(*string* _text_, *number* _r_, *number* _g_, *number* _b_, *integer* _colorId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| text | string | The text of the message. |
| r | number | The red channel value. |
| g | number | The green channel value. |
| b | number | The blue channel value. |
| colorId | integer | The color ID. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
CHAT_SYSTEM:AddMessage("Test message", 1, 1, 1, 0)

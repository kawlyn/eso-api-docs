+++
title = "GetChatFontSize"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# GetChatFontSize

Retrieves the current chat font size setting.

## Signature

```lua
GetChatFontSize()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| fontSize | integer | The current chat font size setting. |

## Example

```lua
local currentChoice = GetChatFontSize()
GetControl(control, "Slider"):SetValue(currentChoice)

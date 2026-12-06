+++
title = "EscapeMarkup"
api_version = "101051"
category = "General"
+++

# EscapeMarkup

Escapes markup characters in a string based on the specified allowed markup type and returns the result.

## Signature

```lua
EscapeMarkup(string text, AllowMarkupType allowMarkupType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| text | string | The string to escape. |
| allowMarkupType | [AllowMarkupType|#AllowMarkupType] | The type of markup to allow. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| escapedText | string | The string with markup characters escaped. |

## Example

```lua
local escapedText = EscapeMarkup("Hello <color=red>World</color>", ALLOW_MARKUP_TYPE_COLOR_ONLY)

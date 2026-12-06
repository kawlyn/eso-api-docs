+++
title = "GetChromaKeyboardKeyByZoGuiKey"
api_version = "101051"
category = "General"
+++

# GetChromaKeyboardKeyByZoGuiKey

Converts a GUI key code to a Chroma Keyboard key.

## Signature

```lua
GetChromaKeyboardKeyByZoGuiKey(*[KeyCode|#KeyCode]* _zoGuiKeyCode_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoGuiKeyCode | [KeyCode|#KeyCode] | The GUI key code to convert. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| chromaKeyboardKey | [ChromaKeyboardKey|#ChromaKeyboardKey] | The Chroma Keyboard key associated with the input GUI key code. |

## Example

```lua
local chromaKey = GetChromaKeyboardKeyByZoGuiKey(guiKey)

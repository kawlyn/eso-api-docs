+++
title = "ShouldKeyCodeUseKeyMarkup"
api_version = "101051"
category = "General"
+++

# ShouldKeyCodeUseKeyMarkup

Determines whether a specific key code should use icon markup instead of text for display.

## Signature

```lua
ShouldKeyCodeUseKeyMarkup(*[KeyCode|#KeyCode]* _keyCode_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keyCode | [KeyCode|#KeyCode] | The key code to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| shouldUseKeyMarkup | bool | True if the key uses icon markup, false otherwise. |

## Example

```lua
local shouldUseIconMarkup = ShouldKeyCodeUseKeyMarkup(KEY_GAMEPAD_LEFT_TRIGGER)

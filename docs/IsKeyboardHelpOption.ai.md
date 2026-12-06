+++
title = "IsKeyboardHelpOption"
api_version = "101051"
category = "General"
+++

# IsKeyboardHelpOption

Checks if a help option is intended for the keyboard interface.

## Signature

```lua
IsKeyboardHelpOption(*[HelpShowOptions|#HelpShowOptions]* _showOption_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| showOption | HelpShowOptions | The help option to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isKeyboardOption | bool | Returns true if the option is a keyboard option. |

## Example

```lua
local showOption = HELP_SHOW_OPTIONS_KEYBOARD
if IsKeyboardHelpOption(showOption) then
    print("This is a keyboard option.")
end

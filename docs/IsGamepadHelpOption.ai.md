+++
title = "IsGamepadHelpOption"
api_version = "101051"
category = "General"
+++

# IsGamepadHelpOption

Checks if a help option is intended for the gamepad interface.

## Signature

```lua
IsGamepadHelpOption(*[HelpShowOptions|#HelpShowOptions]* _showOption_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| showOption | [HelpShowOptions|#HelpShowOptions] | The help option to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isGamepadOption | bool | `true` if the option is intended for the gamepad interface, otherwise `false`. |

## Example

```lua
local showOption = GetHelpInfo(categoryIndex, helpIndex)
if IsGamepadHelpOption(showOption) then
    -- Add entry to gamepad list
end

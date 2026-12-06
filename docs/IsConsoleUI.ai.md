+++
title = "IsConsoleUI"
api_version = "101051"
category = "General"
+++

# IsConsoleUI

Checks whether the game is currently running on a console platform.

## Signature

```lua
IsConsoleUI()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isConsoleUI | bool | True if the game is running on a console, otherwise false. |

## Example

```lua
if not IsConsoleUI() then
    -- Logic specific to PC/Mac
end

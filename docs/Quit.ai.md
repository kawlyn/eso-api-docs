+++
title = "Quit"
api_version = "101051"
category = "General"
+++

# Quit

Exits the game client immediately.

## Signature

```lua
Quit()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SLASH_COMMANDS[GetString(SI_SLASH_QUIT)] = function (txt)
    Quit()
end

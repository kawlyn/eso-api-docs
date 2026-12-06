+++
title = "Logout"
api_version = "101051"
category = "General"
+++

# Logout

Logs the player out of the game.

## Signature

```lua
Logout()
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
SLASH_COMMANDS["/logout"] = function(txt)
    Logout()
end

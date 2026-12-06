+++
title = "ResetKeyboardBindsToDefault"
api_version = "101051"
category = "General"
+++

# ResetKeyboardBindsToDefault

Resets keyboard input bindings to their default configuration.

## Signature

```lua
ResetKeyboardBindsToDefault()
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
{
    text = SI_OPTIONS_RESET,
    callback = function(dialog)
        ResetKeyboardBindsToDefault()
    end
}

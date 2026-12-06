+++
title = "ExitInstanceImmediately"
api_version = "101051"
category = "Group & Instance"
+++

# ExitInstanceImmediately

Triggers the immediate exit of the current group or instance.

## Signature

```lua
ExitInstanceImmediately()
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
    text = SI_DIALOG_ACCEPT,
    callback = function(dialog)
        ExitInstanceImmediately()
    end,
}

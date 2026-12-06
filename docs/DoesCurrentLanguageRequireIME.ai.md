+++
title = "DoesCurrentLanguageRequireIME"
api_version = "101051"
category = "General"
+++

# DoesCurrentLanguageRequireIME

Checks if the current game language requires an Input Method Editor (IME) to be active.

## Signature

```lua
DoesCurrentLanguageRequireIME()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| requiresIME | bool | True if the current language requires an IME, false otherwise. |

## Example

```lua
if DoesCurrentLanguageRequireIME() then
    -- Logic for IME enabled
end

+++
title = "IsViewGenericSelectionMenuAvailable"
api_version = "101051"
category = "General"
+++

# IsViewGenericSelectionMenuAvailable

Determines if the generic selection menu is available to display or interact with.

## Signature

```lua
IsViewGenericSelectionMenuAvailable()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isMenuAvailable | bool | True if the generic selection menu is available, otherwise False. |

## Example

```lua
if IsViewGenericSelectionMenuAvailable() then
    -- Logic to handle menu availability
end

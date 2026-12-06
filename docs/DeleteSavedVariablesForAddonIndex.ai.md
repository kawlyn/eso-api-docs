+++
title = "DeleteSavedVariablesForAddonIndex"
api_version = "101051"
category = "General"
+++

# DeleteSavedVariablesForAddonIndex

Deletes saved variables for the addon at the specified index.

## Signature

```lua
DeleteSavedVariablesForAddonIndex(addOnIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| addOnIndex | luaindex | The index of the addon. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local dialogData =
{
    onConfirmCallback = function()
        DeleteSavedVariablesForAddonIndex(dialog.data.addOnIndex)
    end,
}

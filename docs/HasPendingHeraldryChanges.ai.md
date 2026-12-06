+++
title = "HasPendingHeraldryChanges"
api_version = "101051"
category = "General"
+++

# HasPendingHeraldryChanges

Checks if there are unsaved changes to the guild heraldry.

## Signature

```lua
HasPendingHeraldryChanges()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasPendingChanges | bool | True if there are unsaved changes to the guild heraldry, false otherwise. |

## Example

```lua
visible = function()
    return HasPendingHeraldryChanges()
end

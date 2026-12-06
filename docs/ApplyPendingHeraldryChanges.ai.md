+++
title = "ApplyPendingHeraldryChanges"
api_version = "101051"
category = "General"
+++

# ApplyPendingHeraldryChanges

Applies the changes made to the guild's heraldry.

## Signature

```lua
* ApplyPendingHeraldryChanges()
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
local function OnAccept(dialog)
    ApplyPendingHeraldryChanges()
    dialog.data.owner.pendingTransaction = true
end

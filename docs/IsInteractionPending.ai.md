+++
title = "IsInteractionPending"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# IsInteractionPending

Checks if an interaction is currently pending.

## Signature

```lua
IsInteractionPending()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPending | bool | None |

## Example

```lua
if IsInteractionPending() then
    EndPendingInteraction()
end

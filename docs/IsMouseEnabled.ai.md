+++
title = "IsMouseEnabled"
api_version = "101051"
category = "General"
+++

# IsMouseEnabled

Checks whether the control allows mouse interaction.

## Signature

```lua
IsMouseEnabled()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| enabled | bool | True if the control allows mouse interaction, false otherwise. |

## Example

```lua
if control:IsMouseEnabled() then
    -- Handle mouse interaction
end

+++
title = "IsResurrectPending"
api_version = "101051"
category = "General"
+++

# IsResurrectPending

Checks if a resurrection is currently pending.

## Signature

```lua
IsResurrectPending()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| resurrectPending | bool | Checks if a resurrection is currently pending. |

## Example

```lua
if IsResurrectPending() then
    print("Resurrection pending")
end

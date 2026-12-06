+++
title = "IsStoreEmpty"
api_version = "101051"
category = "General"
+++

# IsStoreEmpty

Checks if the player's inventory is empty and returns a boolean value indicating the result.

## Signature

```lua
IsStoreEmpty()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isEmpty | bool | Returns `true` if the player's inventory is empty, otherwise `false`. |

## Example

```lua
if IsStoreEmpty() then
    -- Handle empty inventory case
else
    -- Handle non-empty inventory case
end

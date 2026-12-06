+++
title = "IsDiggingGameOver"
api_version = "101051"
category = "General"
+++

# IsDiggingGameOver

Checks whether the antiquity digging interaction has finished.

## Signature

```lua
IsDiggingGameOver()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isGameOver | bool | True if the antiquity digging interaction has finished, false otherwise. |

## Example

```lua
if not IsDiggingGameOver() then
    -- Logic to handle the digging event
end
